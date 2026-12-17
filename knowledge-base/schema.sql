CREATE TABLE jurisdiction(code TEXT PRIMARY KEY,name TEXT NOT NULL,status TEXT NOT NULL);
CREATE TABLE source(id TEXT PRIMARY KEY,title TEXT,url TEXT,status TEXT);
CREATE TABLE jurisdiction_source(code TEXT REFERENCES jurisdiction(code), source_id TEXT REFERENCES source(id), PRIMARY KEY(code,source_id));
CREATE TABLE researcher(name TEXT PRIMARY KEY,field TEXT,evidence TEXT);
CREATE TABLE lesson(id TEXT PRIMARY KEY,block TEXT,title TEXT,status TEXT);
CREATE TABLE research_claim(id TEXT PRIMARY KEY,claim TEXT NOT NULL,source_id TEXT REFERENCES source(id),status TEXT NOT NULL CHECK(status IN ('pending','verified','disputed')), reviewed_by TEXT);
CREATE TABLE method(id TEXT PRIMARY KEY,name TEXT NOT NULL);
CREATE TABLE operator(id TEXT PRIMARY KEY,name TEXT NOT NULL,jurisdiction_code TEXT REFERENCES jurisdiction(code));
CREATE TABLE regulation(id TEXT PRIMARY KEY,jurisdiction_code TEXT REFERENCES jurisdiction(code),source_id TEXT REFERENCES source(id),effective_date TEXT);
CREATE TABLE game(id TEXT PRIMARY KEY,operator_id TEXT REFERENCES operator(id),name TEXT);
CREATE TABLE historical_case(id TEXT PRIMARY KEY,source_id TEXT REFERENCES source(id),summary TEXT,status TEXT);

CREATE TABLE lesson_alias(id TEXT PRIMARY KEY,target TEXT NOT NULL REFERENCES lesson(id),reason TEXT NOT NULL);
CREATE TABLE curriculum_block(id TEXT PRIMARY KEY,title TEXT NOT NULL,lesson_count INTEGER NOT NULL,prerequisites_json TEXT NOT NULL,review_rationale TEXT NOT NULL);
