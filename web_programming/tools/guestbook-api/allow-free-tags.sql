-- 기존 글은 보존하고 새 글의 book_id에 학생이 정한 태그를 허용한다.
begin;
alter table public.guestbook
  drop constraint if exists guestbook_book_id_fkey,
  drop constraint if exists guestbook_book_id_check,
  add constraint guestbook_book_id_check
    check (char_length(book_id) <= 40 and book_id ~ '[^[:space:]]');
commit;
notify pgrst, 'reload schema';
