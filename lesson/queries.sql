-- Открой свою копию lesson02.sqlite. Команда показа пути есть в окне.
SELECT * FROM sessions;
SELECT id, position, seconds, image_ref FROM frames WHERE session_id='B' ORDER BY position;
SELECT frame_id, reason FROM alerts;
SELECT f.id, f.seconds, a.label FROM frames f LEFT JOIN annotations a ON f.id=a.frame_id
WHERE f.session_id='A' ORDER BY f.position;
SELECT label, COUNT(*) AS total FROM annotations GROUP BY label;
