-- ============================================================================
-- Supabase schema for the Auto Job Applier
-- ----------------------------------------------------------------------------
-- Cloud-synced replacement / mirror for the local CSV logs:
--   all excels/all_applied_applications_history.csv  -> public.applied_jobs
--   all excels/all_failed_applications_history.csv   -> public.failed_jobs
--
-- Apply it with either:
--   * Supabase Studio -> SQL Editor -> paste & run, or
--   * the Supabase MCP server (installed via supabase-plugin): ask your agent to
--     "apply modules/integrations/supabase_schema.sql to my project".
--
-- Column names are snake_case versions of the CSV headers.  `job_id` is unique
-- so the applier can UPSERT (merge-duplicates) and never double-log a job.
-- ============================================================================

create table if not exists public.applied_jobs (
    job_id            text primary key,
    title             text,
    company           text,
    work_location     text,
    work_style        text,
    about_job         text,
    experience_required text,
    skills_required   text,
    hr_name           text,
    hr_link           text,
    resume            text,
    reposted          boolean,
    date_posted       text,
    date_applied      text,
    job_link          text,
    external_job_link text,
    questions_found   text,
    connect_request   text,
    applied_at        timestamptz not null default now()
);

create table if not exists public.failed_jobs (
    id                bigint generated always as identity primary key,
    job_id            text,
    job_link          text,
    resume_tried      text,
    date_listed       text,
    date_tried        text,
    assumed_reason    text,
    stack_trace       text,
    external_job_link text,
    screenshot_name   text,
    failed_at         timestamptz not null default now()
);

create index if not exists applied_jobs_company_idx  on public.applied_jobs (company);
create index if not exists applied_jobs_applied_at_idx on public.applied_jobs (applied_at desc);
create index if not exists failed_jobs_job_id_idx     on public.failed_jobs (job_id);

-- ----------------------------------------------------------------------------
-- Row Level Security
-- ----------------------------------------------------------------------------
-- The bot writes with the service_role key (bypasses RLS).  Enable RLS so the
-- anon/public key cannot read your application history, then add your own
-- authenticated-read policy if you build a hosted dashboard.
alter table public.applied_jobs enable row level security;
alter table public.failed_jobs  enable row level security;

-- Handy analytics view for a future dashboard.
create or replace view public.applied_jobs_daily as
select date_trunc('day', applied_at) as day,
       count(*)                      as applications
from public.applied_jobs
group by 1
order by 1 desc;
