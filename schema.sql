-- فارمسي بيوتي (Pharmacy Beauty): قاعدة البيانات
-- انسخ هذا الملف كاملاً في Supabase → SQL Editor واضغط Run مرة واحدة.

create table if not exists products (
  id bigint generated always as identity primary key,
  name text not null,
  brand text default '',
  category text default '',
  price integer not null check (price >= 0),
  old_price integer default 0,
  image_url text,
  description text default '',
  shape text default 'bottle',
  color text default '#c98aa6',
  active boolean default true,
  created_at timestamptz default now()
);

create table if not exists settings (
  id integer primary key default 1 check (id = 1),
  data jsonb not null default '{}'
);

create table if not exists orders (
  id bigint generated always as identity primary key,
  no text unique not null,
  name text not null,
  phone text not null,
  gov text,
  addr text,
  note text,
  items jsonb not null,
  sub integer,
  fee integer,
  total integer,
  status text not null default 'جديد',
  staff_note text,
  status_at timestamptz default now(),
  created_at timestamptz default now()
);

alter table products enable row level security;
alter table settings enable row level security;
alter table orders   enable row level security;

-- الزبائن: يقرؤون المنتجات المفعّلة والإعدادات، ويضيفون طلباً جديداً فقط
create policy "public read products" on products for select using (active or auth.role() = 'authenticated');
create policy "public read settings" on settings for select using (true);
create policy "public place order"   on orders   for insert to anon, authenticated with check (status = 'جديد');

-- الموظفون المسجّلون: صلاحية كاملة
create policy "staff products" on products for all to authenticated using (true) with check (true);
create policy "staff settings" on settings for all to authenticated using (true) with check (true);
create policy "staff orders"   on orders   for all to authenticated using (true) with check (true);

-- تتبّع الطلب للزبون برقم الطلب + رقم هاتفه فقط
create or replace function track_order(p_no text, p_phone text) returns text
language sql security definer set search_path = public as $$
  select status from orders where no = p_no and phone = p_phone
$$;
grant execute on function track_order(text, text) to anon, authenticated;

-- صور المنتجات
insert into storage.buckets (id, name, public) values ('products', 'products', true)
on conflict (id) do nothing;
create policy "staff upload images" on storage.objects for insert to authenticated with check (bucket_id = 'products');
create policy "staff update images" on storage.objects for update to authenticated using (bucket_id = 'products');
create policy "staff delete images" on storage.objects for delete to authenticated using (bucket_id = 'products');

-- الإعدادات الأولية (تُعدّل لاحقاً من لوحة التحكم)
insert into settings (id, data) values (1, '{
  "name": "فارمسي بيوتي",
  "whatsapp": "",
  "freeOver": 50000,
  "defDays": "2-4 أيام",
  "cats": ["مكياج","عناية بالوجه","عناية بالجسم","الشعر","العطور","الأطفال","العيون والشفاه"],
  "fees": {"بغداد":3000,"البصرة":5000,"نينوى":5000,"أربيل":5000,"النجف":5000,"كربلاء":5000,"بابل":5000,"ذي قار":5000,"ميسان":5000,"واسط":5000,"الديوانية":5000,"المثنى":5000,"الأنبار":5000,"صلاح الدين":5000,"ديالى":5000,"كركوك":5000,"السليمانية":5000,"دهوك":5000},
  "days": {"بغداد":"1-2 يوم"}
}') on conflict (id) do nothing;

-- إشعار فوري بالطلبات الجديدة في لوحة التحكم
alter publication supabase_realtime add table orders;

-- وقت آخر تغيير لحالة الطلب + حذف الملغي والمكتمل تلقائياً بعد 15 يوم
create or replace function orders_touch_status() returns trigger
language plpgsql as $$
begin
  if new.status is distinct from old.status then new.status_at := now(); end if;
  return new;
end $$;
drop trigger if exists orders_status_at on orders;
create trigger orders_status_at before update on orders
for each row execute function orders_touch_status();

create extension if not exists pg_cron;
select cron.schedule('delete-old-orders', '0 0 * * *',
  $$delete from public.orders where status in ('ملغي','تم التسليم') and coalesce(status_at, created_at) < now() - interval '15 days'$$);

-- منتجات تطلب من الزبون كتابة اللون / درجة اللون (تُفعّل لكل منتج من لوحة التحكم)
-- القيم تنحفظ ويا كل منتج داخل items بالطلب (col, sh)
alter table products add column if not exists ask_color boolean default false;
alter table products add column if not exists ask_shade boolean default false;
