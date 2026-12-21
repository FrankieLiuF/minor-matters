-- The INTEGER PRIMARY KEY aliases rowid. No extra indexes or visitor records.
-- 0 = total, 1 = timeline, 2 = thoughts, 3 = archive, YYYYMMDD = issue.
CREATE TABLE IF NOT EXISTS page_views (
  page_id INTEGER PRIMARY KEY,
  views INTEGER NOT NULL CHECK (views >= 0)
);
