-- baseline data for a fresh cms_prod install (exported from staging)
INSERT INTO `wp_users` (`ID`,`user_login`,`user_pass`,`user_email`,`user_registered`,`user_status`,`display_name`) VALUES
(1,'admin','$P$Bn8Xc9qLpV2mR4tZ7wQ0kF3dH6sJ8u/','webmaster@cms-internal.net','2019-03-11 09:42:18',0,'Site Admin'),
(2,'mlozano','$P$Bq2Df5gH7jK9lM1nP3rT5vW7xY9zA0b','m.lozano@cms-internal.net','2020-07-22 14:05:51',0,'Mariana Lozano'),
(3,'jcastro','$P$BzR4tY6uI8oP0aS2dF4gH6jK8lZ1xC3','j.castro@cms-internal.net','2021-01-08 11:18:30',0,'Julian Castro'),
(4,'editor','$P$BvN3mB5xZ7cV9bN1mQ3wE5rT7yU9iO2','editor@cms-internal.net','2021-09-14 16:47:02',0,'Content Editor'),
(5,'backup_svc','$P$BkL8jH6gF4dS2aP0oI8uY6tR4eW2qZ1','noreply@cms-internal.net','2022-02-19 03:00:00',0,'Backup Service');

INSERT INTO `wp_usermeta` (`user_id`,`meta_key`,`meta_value`) VALUES
(1,'wp_capabilities','a:1:{s:13:"administrator";b:1;}'),
(1,'last_login','2026-06-12 22:41:07'),
(2,'wp_capabilities','a:1:{s:6:"editor";b:1;}'),
(3,'wp_capabilities','a:1:{s:6:"author";b:1;}'),
(4,'wp_capabilities','a:1:{s:6:"editor";b:1;}'),
(5,'wp_capabilities','a:1:{s:10:"subscriber";b:1;}');

INSERT INTO `wp_options` (`option_name`,`option_value`,`autoload`) VALUES
('siteurl','https://cms-internal.net','yes'),
('home','https://cms-internal.net','yes'),
('blogname','Corporate CMS','yes'),
('admin_email','webmaster@cms-internal.net','yes'),
('template','twentyseventeen','yes'),
('WPLANG','en_US','yes'),
('users_can_register','0','yes'),
('default_role','subscriber','yes');

INSERT INTO `wp_posts` (`ID`,`post_author`,`post_date`,`post_content`,`post_title`,`post_status`,`post_name`,`post_type`) VALUES
(10,1,'2025-11-03 10:00:00','Scheduled maintenance window this Friday 02:00-04:00 UTC.','Planned maintenance','publish','planned-maintenance','post'),
(11,2,'2025-12-15 09:30:00','Q4 newsletter is live. Check the marketing folder for assets.','Q4 newsletter','publish','q4-newsletter','post'),
(12,3,'2026-01-20 13:12:00','Draft of the new pricing page. Do not publish yet.','Pricing page draft','draft','pricing-page-draft','post'),
(13,2,'2026-03-02 08:45:00','Updated the contact form recipients.','Contact form update','publish','contact-form-update','post');

INSERT INTO `wp_comments` (`comment_post_ID`,`comment_author_email`,`comment_date`,`comment_content`,`comment_approved`) VALUES
(10,'ops@cms-internal.net','2025-11-03 12:20:00','Thanks for the heads up.','1'),
(11,'reader@example.org','2025-12-16 18:02:00','Where can I unsubscribe?','1');
