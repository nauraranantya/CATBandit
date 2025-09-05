-- phpMyAdmin SQL Dump
-- version 4.8.3
-- https://www.phpmyadmin.net/
--
-- Host: 127.0.0.1
-- Generation Time: Mar 21, 2019 at 05:10 PM
-- Server version: 10.1.36-MariaDB
-- PHP Version: 7.2.11

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
SET AUTOCOMMIT = 0;
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Database: `cat_desertasi`
--

-- --------------------------------------------------------

--
-- Table structure for table `answers`
--

CREATE TABLE `answers` (
  `id` int(11) NOT NULL,
  `question_id` int(11) NOT NULL,
  `description` longtext NOT NULL,
  `is_right_answer` int(11) NOT NULL DEFAULT '0',
  `created_at` timestamp NULL DEFAULT NULL,
  `updated_at` timestamp NULL DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=latin1;

--
-- Dumping data for table `answers`
--

INSERT INTO `answers` (`id`, `question_id`, `description`, `is_right_answer`, `created_at`, `updated_at`) VALUES
(1, 7, '100', 0, '2018-12-15 15:29:28', '2019-03-20 07:04:59'),
(2, 7, '10', 0, '2018-12-15 15:29:28', '2019-03-20 07:04:59'),
(3, 7, '20', 0, '2018-12-15 15:29:28', '2019-03-20 07:04:59'),
(4, 7, '45', 0, '2018-12-15 15:29:28', '2019-03-20 07:04:59'),
(5, 7, '120', 0, '2018-12-15 15:29:28', '2019-03-20 07:04:59'),
(7, 8, '<!DOCTYPE html>\r\n<html>\r\n<head>\r\n</head>\r\n<body>\r\n<p>keyboard</p>\r\n</body>\r\n</html>', 0, '2018-12-18 11:33:01', '2019-03-20 07:04:59'),
(8, 8, '<!DOCTYPE html>\r\n<html>\r\n<head>\r\n</head>\r\n<body>\r\n<p>Monitor</p>\r\n</body>\r\n</html>', 0, '2018-12-18 11:33:01', '2019-03-20 07:04:59'),
(9, 8, '<!DOCTYPE html>\r\n<html>\r\n<head>\r\n</head>\r\n<body>\r\n<p>Mouse</p>\r\n</body>\r\n</html>', 0, '2018-12-18 11:33:01', '2019-03-20 07:04:59'),
(10, 8, '<!DOCTYPE html>\r\n<html>\r\n<head>\r\n</head>\r\n<body>\r\n<p>CPU</p>\r\n</body>\r\n</html>', 0, '2018-12-18 11:33:01', '2019-03-20 07:04:59'),
(12, 8, '<!DOCTYPE html>\r\n<html>\r\n<head>\r\n</head>\r\n<body>\r\n<p>RAM</p>\r\n</body>\r\n</html>', 0, '2018-12-23 05:46:03', '2019-03-20 07:04:59'),
(13, 9, '<!DOCTYPE html>\r\n<html>\r\n<head>\r\n</head>\r\n<body>\r\n<p>Deliberasi</p>\r\n</body>\r\n</html>', 0, '2018-12-23 11:48:26', '2019-03-20 07:04:59'),
(14, 9, '<!DOCTYPE html>\r\n<html>\r\n<head>\r\n</head>\r\n<body>\r\n<p>Proses penyusutan air</p>\r\n</body>\r\n</html>', 0, '2018-12-23 11:48:27', '2019-03-20 07:04:59'),
(15, 9, '<!DOCTYPE html>\r\n<html>\r\n<head>\r\n</head>\r\n<body>\r\n<p>Kehilangan cairan tubuh</p>\r\n</body>\r\n</html>', 0, '2018-12-23 11:48:27', '2019-03-20 07:04:59'),
(16, 9, '<!DOCTYPE html>\r\n<html>\r\n<head>\r\n</head>\r\n<body>\r\n<p>pembakaran hutan</p>\r\n</body>\r\n</html>', 0, '2018-12-23 11:48:27', '2019-03-20 07:04:59'),
(17, 9, '<!DOCTYPE html>\r\n<html>\r\n<head>\r\n</head>\r\n<body>\r\n<p>Delegasi</p>\r\n</body>\r\n</html>', 0, '2018-12-23 11:48:27', '2019-03-20 07:04:59'),
(18, 10, '<!DOCTYPE html>\r\n<html>\r\n<head>\r\n</head>\r\n<body>\r\n<p>berpindah tempat</p>\r\n</body>\r\n</html>', 0, '2018-12-23 11:54:23', '2019-03-20 07:04:59'),
(19, 10, '<!DOCTYPE html>\r\n<html>\r\n<head>\r\n</head>\r\n<body>\r\n<p>menetap</p>\r\n</body>\r\n</html>', 0, '2018-12-23 11:54:23', '2019-03-20 07:04:59'),
(20, 10, '<!DOCTYPE html>\r\n<html>\r\n<head>\r\n</head>\r\n<body>\r\n<p>berjalan</p>\r\n</body>\r\n</html>', 0, '2018-12-23 11:54:23', '2019-03-20 07:04:59'),
(21, 10, '<!DOCTYPE html>\r\n<html>\r\n<head>\r\n</head>\r\n<body>\r\n<p>berlari</p>\r\n</body>\r\n</html>', 0, '2018-12-23 11:54:23', '2019-03-20 07:04:59'),
(22, 10, '<!DOCTYPE html>\r\n<html>\r\n<head>\r\n</head>\r\n<body>\r\n<p>kuat</p>\r\n</body>\r\n</html>', 0, '2018-12-23 11:54:23', '2019-03-20 07:04:59'),
(23, 11, '<!DOCTYPE html>\r\n<html>\r\n<head>\r\n</head>\r\n<body>\r\n<p>1</p>\r\n</body>\r\n</html>', 0, '2018-12-23 11:56:12', '2019-03-20 07:04:59'),
(24, 11, '<!DOCTYPE html>\r\n<html>\r\n<head>\r\n</head>\r\n<body>\r\n<p>2</p>\r\n</body>\r\n</html>', 0, '2018-12-23 11:56:12', '2019-03-20 07:04:59'),
(25, 11, '<!DOCTYPE html>\r\n<html>\r\n<head>\r\n</head>\r\n<body>\r\n<p>3</p>\r\n</body>\r\n</html>', 0, '2018-12-23 11:56:12', '2019-03-20 07:04:59'),
(26, 11, '<!DOCTYPE html>\r\n<html>\r\n<head>\r\n</head>\r\n<body>\r\n<p>4</p>\r\n</body>\r\n</html>', 0, '2018-12-23 11:56:13', '2019-03-20 07:04:59'),
(27, 11, '<!DOCTYPE html>\r\n<html>\r\n<head>\r\n</head>\r\n<body>\r\n<p>5</p>\r\n</body>\r\n</html>', 0, '2018-12-23 11:56:13', '2019-03-20 07:04:59'),
(28, 12, '<!DOCTYPE html>\r\n<html>\r\n<head>\r\n</head>\r\n<body>\r\n<p>Habitat</p>\r\n</body>\r\n</html>', 0, '2018-12-23 12:00:12', '2019-03-20 07:04:59'),
(29, 12, '<!DOCTYPE html>\r\n<html>\r\n<head>\r\n</head>\r\n<body>\r\n<p>habitat dan morfologi</p>\r\n</body>\r\n</html>', 0, '2018-12-23 12:00:12', '2019-03-20 07:04:59'),
(30, 12, '<!DOCTYPE html>\r\n<html>\r\n<head>\r\n</head>\r\n<body>\r\n<p>ciri bentuk luar tubuh</p>\r\n</body>\r\n</html>', 0, '2018-12-23 12:00:12', '2019-03-20 07:04:59'),
(31, 12, '<!DOCTYPE html>\r\n<html>\r\n<head>\r\n</head>\r\n<body>\r\n<p>kekerabatan secara evolusi</p>\r\n</body>\r\n</html>', 0, '2018-12-23 12:00:12', '2019-03-20 07:04:59'),
(32, 12, '<!DOCTYPE html>\r\n<html>\r\n<head>\r\n</head>\r\n<body>\r\n<p>habitus (perawakan)</p>\r\n</body>\r\n</html>', 0, '2018-12-23 12:00:12', '2019-03-20 07:04:59'),
(33, 13, '<!DOCTYPE html>\r\n<html>\r\n<head>\r\n</head>\r\n<body>\r\n<p>16 Agustus 1945</p>\r\n</body>\r\n</html>', 0, '2018-12-23 12:04:15', '2019-03-20 07:04:59'),
(34, 13, '<!DOCTYPE html>\r\n<html>\r\n<head>\r\n</head>\r\n<body>\r\n<p>17 Agustus 1944</p>\r\n</body>\r\n</html>', 0, '2018-12-23 12:04:16', '2019-03-20 07:04:59'),
(35, 13, '<!DOCTYPE html>\r\n<html>\r\n<head>\r\n</head>\r\n<body>\r\n<p>17 Agustus 1945</p>\r\n</body>\r\n</html>', 0, '2018-12-23 12:04:16', '2019-03-20 07:04:59'),
(36, 13, '<!DOCTYPE html>\r\n<html>\r\n<head>\r\n</head>\r\n<body>\r\n<p>16 Agustus 1944</p>\r\n</body>\r\n</html>', 0, '2018-12-23 12:04:16', '2019-03-20 07:04:59'),
(37, 13, '<!DOCTYPE html>\r\n<html>\r\n<head>\r\n</head>\r\n<body>\r\n<p>16 April 1945</p>\r\n</body>\r\n</html>', 0, '2018-12-23 12:04:16', '2019-03-20 07:04:59'),
(38, 14, '<!DOCTYPE html>\r\n<html>\r\n<head>\r\n</head>\r\n<body>\r\n<p>1942</p>\r\n</body>\r\n</html>', 0, '2018-12-23 12:06:49', '2019-03-20 07:04:59'),
(39, 14, '<!DOCTYPE html>\r\n<html>\r\n<head>\r\n</head>\r\n<body>\r\n<p>1943</p>\r\n</body>\r\n</html>', 0, '2018-12-23 12:06:49', '2019-03-20 07:04:59'),
(40, 14, '<!DOCTYPE html>\r\n<html>\r\n<head>\r\n</head>\r\n<body>\r\n<p>1941</p>\r\n</body>\r\n</html>', 0, '2018-12-23 12:06:49', '2019-03-20 07:04:59'),
(41, 14, '<!DOCTYPE html>\r\n<html>\r\n<head>\r\n</head>\r\n<body>\r\n<p>1944</p>\r\n</body>\r\n</html>', 0, '2018-12-23 12:06:49', '2019-03-20 07:04:59'),
(42, 14, '<!DOCTYPE html>\r\n<html>\r\n<head>\r\n</head>\r\n<body>\r\n<p>1940</p>\r\n</body>\r\n</html>', 0, '2018-12-23 12:06:49', '2019-03-20 07:04:59'),
(43, 15, '<!DOCTYPE html>\r\n<html>\r\n<head>\r\n</head>\r\n<body>\r\n<p>Dr. James Naismith</p>\r\n</body>\r\n</html>', 0, '2018-12-23 12:09:57', '2019-03-20 07:04:59'),
(44, 15, '<!DOCTYPE html>\r\n<html>\r\n<head>\r\n</head>\r\n<body>\r\n<p>Thomas Alva Edison</p>\r\n</body>\r\n</html>', 0, '2018-12-23 12:09:57', '2019-03-20 07:04:59'),
(45, 15, '<!DOCTYPE html>\r\n<html>\r\n<head>\r\n</head>\r\n<body>\r\n<p>Nikola Tesla</p>\r\n</body>\r\n</html>', 0, '2018-12-23 12:09:57', '2019-03-20 07:04:59'),
(46, 15, '<!DOCTYPE html>\r\n<html>\r\n<head>\r\n</head>\r\n<body>\r\n<p>William G. Morgan</p>\r\n</body>\r\n</html>', 0, '2018-12-23 12:09:57', '2019-03-20 07:04:59'),
(47, 15, '<!DOCTYPE html>\r\n<html>\r\n<head>\r\n</head>\r\n<body>\r\n<p>Jaques &amp; Son Ltd</p>\r\n</body>\r\n</html>', 0, '2018-12-23 12:09:57', '2019-03-20 07:04:59'),
(48, 16, '<!DOCTYPE html>\r\n<html>\r\n<head>\r\n</head>\r\n<body>\r\n<p>1 x 90 menit</p>\r\n</body>\r\n</html>', 0, '2018-12-23 12:11:30', '2019-03-20 07:04:59'),
(49, 16, '<!DOCTYPE html>\r\n<html>\r\n<head>\r\n</head>\r\n<body>\r\n<p>2 x 45 menit</p>\r\n</body>\r\n</html>', 0, '2018-12-23 12:11:30', '2019-03-20 07:04:59'),
(50, 16, '<!DOCTYPE html>\r\n<html>\r\n<head>\r\n</head>\r\n<body>\r\n<p>3 x 30 menit</p>\r\n</body>\r\n</html>', 0, '2018-12-23 12:11:30', '2019-03-20 07:04:59'),
(51, 16, '<!DOCTYPE html>\r\n<html>\r\n<head>\r\n</head>\r\n<body>\r\n<p>5 x 9 menit</p>\r\n</body>\r\n</html>', 0, '2018-12-23 12:11:30', '2019-03-20 07:04:59'),
(52, 16, '<!DOCTYPE html>\r\n<html>\r\n<head>\r\n</head>\r\n<body>\r\n<p>45 x 2 menit</p>\r\n</body>\r\n</html>', 0, '2018-12-23 12:11:31', '2019-03-20 07:04:59'),
(53, 17, '<!DOCTYPE html>\r\n<html>\r\n<head>\r\n</head>\r\n<body>\r\n<p>1</p>\r\n</body>\r\n</html>', 0, '2019-02-24 08:56:36', '2019-03-20 07:04:59'),
(54, 17, '<!DOCTYPE html>\r\n<html>\r\n<head>\r\n</head>\r\n<body>\r\n<p>2</p>\r\n</body>\r\n</html>', 0, '2019-02-24 08:56:36', '2019-03-20 07:04:59'),
(55, 17, '<!DOCTYPE html>\r\n<html>\r\n<head>\r\n</head>\r\n<body>\r\n<p>3</p>\r\n</body>\r\n</html>', 0, '2019-02-24 08:56:36', '2019-03-20 07:04:59'),
(56, 17, '<!DOCTYPE html>\r\n<html>\r\n<head>\r\n</head>\r\n<body>\r\n<p>4</p>\r\n</body>\r\n</html>', 0, '2019-02-24 08:56:36', '2019-03-20 07:04:59'),
(57, 17, '<!DOCTYPE html>\r\n<html>\r\n<head>\r\n</head>\r\n<body>\r\n<p>5</p>\r\n</body>\r\n</html>', 0, '2019-02-24 08:56:36', '2019-03-20 07:04:59'),
(58, 18, '<!DOCTYPE html>\r\n<html>\r\n<head>\r\n</head>\r\n<body>\r\n<p>1</p>\r\n</body>\r\n</html>', 0, '2019-02-24 09:34:31', '2019-03-20 07:04:59'),
(59, 18, '<!DOCTYPE html>\r\n<html>\r\n<head>\r\n</head>\r\n<body>\r\n<p>2</p>\r\n</body>\r\n</html>', 0, '2019-02-24 09:34:31', '2019-03-20 07:04:59'),
(60, 18, '<!DOCTYPE html>\r\n<html>\r\n<head>\r\n</head>\r\n<body>\r\n<p>3</p>\r\n</body>\r\n</html>', 0, '2019-02-24 09:34:31', '2019-03-20 07:04:59'),
(61, 18, '<!DOCTYPE html>\r\n<html>\r\n<head>\r\n</head>\r\n<body>\r\n<p>4</p>\r\n</body>\r\n</html>', 0, '2019-02-24 09:34:31', '2019-03-20 07:04:59'),
(62, 18, '<!DOCTYPE html>\r\n<html>\r\n<head>\r\n</head>\r\n<body>\r\n<p>5</p>\r\n</body>\r\n</html>', 0, '2019-02-24 09:34:32', '2019-03-20 07:04:59'),
(63, 19, '<!DOCTYPE html>\r\n<html>\r\n<head>\r\n</head>\r\n<body>\r\n<p>Yth. Bapak Kepala SMA Muhammadiyah 03 Bangun Rejo</p>\r\n</body>\r\n</html>', 0, '2019-02-24 09:36:22', '2019-03-20 07:04:59'),
(64, 19, '<!DOCTYPE html>\r\n<html>\r\n<head>\r\n</head>\r\n<body>\r\n<p>Yth. Bapak Kepala Sekolah SMAN BANGUN REJO</p>\r\n</body>\r\n</html>', 0, '2019-02-24 09:36:22', '2019-03-20 07:04:59'),
(65, 19, '<!DOCTYPE html>\r\n<html>\r\n<head>\r\n</head>\r\n<body>\r\n<p>YTH. Kepada bapak kepala sekolah SMA Muhammadiyah 03 Bangun Rejo</p>\r\n</body>\r\n</html>', 0, '2019-02-24 09:36:22', '2019-03-20 07:04:59'),
(66, 19, '<!DOCTYPE html>\r\n<html>\r\n<head>\r\n</head>\r\n<body>\r\n<p>YTH. KEPALA SEKOLAH SMAN 01 BANGUN REJO</p>\r\n</body>\r\n</html>', 0, '2019-02-24 09:36:22', '2019-03-20 07:04:59'),
(67, 19, '<!DOCTYPE html>\r\n<html>\r\n<head>\r\n</head>\r\n<body>\r\n<p>Yth. Kepsek SMA Muhammadiyah 03 Bangun Rejo</p>\r\n</body>\r\n</html>', 0, '2019-02-24 09:36:22', '2019-03-20 07:04:59'),
(68, 20, '<!DOCTYPE html>\r\n<html>\r\n<head>\r\n</head>\r\n<body>\r\n<p>Tema</p>\r\n</body>\r\n</html>', 0, '2019-03-16 07:31:57', '2019-03-20 07:04:59'),
(69, 20, '<!DOCTYPE html>\r\n<html>\r\n<head>\r\n</head>\r\n<body>\r\n<p>Amanat</p>\r\n</body>\r\n</html>', 0, '2019-03-16 07:31:57', '2019-03-20 07:04:59'),
(70, 20, '<!DOCTYPE html>\r\n<html>\r\n<head>\r\n</head>\r\n<body>\r\n<p>Alur</p>\r\n</body>\r\n</html>', 0, '2019-03-16 07:31:57', '2019-03-20 07:04:59'),
(71, 20, '<!DOCTYPE html>\r\n<html>\r\n<head>\r\n</head>\r\n<body>\r\n<p>Penokohan</p>\r\n</body>\r\n</html>', 0, '2019-03-16 07:31:58', '2019-03-20 07:04:59'),
(72, 20, '<!DOCTYPE html>\r\n<html>\r\n<head>\r\n</head>\r\n<body>\r\n<p>Latar</p>\r\n</body>\r\n</html>', 0, '2019-03-16 07:31:58', '2019-03-20 07:04:59'),
(73, 21, '<!DOCTYPE html>\r\n<html>\r\n<head>\r\n</head>\r\n<body>\r\n<p>am</p>\r\n</body>\r\n</html>', 0, '2019-03-20 01:43:52', '2019-03-20 07:04:59'),
(74, 21, '<!DOCTYPE html>\r\n<html>\r\n<head>\r\n</head>\r\n<body>\r\n<p>is</p>\r\n</body>\r\n</html>', 0, '2019-03-20 01:43:52', '2019-03-20 07:04:59'),
(75, 21, '<!DOCTYPE html>\r\n<html>\r\n<head>\r\n</head>\r\n<body>\r\n<p>have</p>\r\n</body>\r\n</html>', 0, '2019-03-20 01:43:53', '2019-03-20 07:04:59'),
(76, 21, '<!DOCTYPE html>\r\n<html>\r\n<head>\r\n</head>\r\n<body>\r\n<p>had</p>\r\n</body>\r\n</html>', 0, '2019-03-20 01:43:53', '2019-03-20 07:04:59'),
(77, 21, '<!DOCTYPE html>\r\n<html>\r\n<head>\r\n</head>\r\n<body>\r\n<p>are</p>\r\n</body>\r\n</html>', 0, '2019-03-20 01:43:53', '2019-03-20 07:04:59'),
(78, 22, '<!DOCTYPE html>\r\n<html>\r\n<head>\r\n</head>\r\n<body>\r\n<p>give</p>\r\n</body>\r\n</html>', 0, '2019-03-20 06:34:45', '2019-03-20 07:04:59'),
(79, 22, '<!DOCTYPE html>\r\n<html>\r\n<head>\r\n</head>\r\n<body>\r\n<p>go</p>\r\n</body>\r\n</html>', 0, '2019-03-20 06:34:45', '2019-03-20 07:04:59'),
(80, 22, '<!DOCTYPE html>\r\n<html>\r\n<head>\r\n</head>\r\n<body>\r\n<p>gotten</p>\r\n</body>\r\n</html>', 0, '2019-03-20 06:34:45', '2019-03-20 07:04:59'),
(81, 22, '<!DOCTYPE html>\r\n<html>\r\n<head>\r\n</head>\r\n<body>\r\n<p>got</p>\r\n</body>\r\n</html>', 0, '2019-03-20 06:34:45', '2019-03-20 07:04:59'),
(82, 22, '<!DOCTYPE html>\r\n<html>\r\n<head>\r\n</head>\r\n<body>\r\n<p>given</p>\r\n</body>\r\n</html>', 0, '2019-03-20 06:34:45', '2019-03-20 07:04:59'),
(83, 23, '<!DOCTYPE html>\r\n<html>\r\n<head>\r\n</head>\r\n<body>\r\n<p>Lemon Basil</p>\r\n</body>\r\n</html>', 1, '2019-03-20 07:03:25', '2019-03-20 07:05:06'),
(84, 23, '<!DOCTYPE html>\r\n<html>\r\n<head>\r\n</head>\r\n<body>\r\n<p>Orange</p>\r\n</body>\r\n</html>', 0, '2019-03-20 07:03:25', '2019-03-20 07:05:14'),
(85, 23, '<!DOCTYPE html>\r\n<html>\r\n<head>\r\n</head>\r\n<body>\r\n<p>Fruits</p>\r\n</body>\r\n</html>', 0, '2019-03-20 07:03:25', '2019-03-20 07:05:21'),
(86, 23, '<!DOCTYPE html>\r\n<html>\r\n<head>\r\n</head>\r\n<body>\r\n<p>Melon</p>\r\n</body>\r\n</html>', 0, '2019-03-20 07:03:26', '2019-03-20 07:05:29'),
(87, 23, '<!DOCTYPE html>\r\n<html>\r\n<head>\r\n</head>\r\n<body>\r\n<p>Wash hand in ther bathroom</p>\r\n</body>\r\n</html>', 0, '2019-03-20 07:03:26', '2019-03-20 07:04:59');

-- --------------------------------------------------------

--
-- Table structure for table `answer_examples`
--

CREATE TABLE `answer_examples` (
  `id` int(11) NOT NULL,
  `question_example_id` int(11) NOT NULL,
  `description` longtext NOT NULL,
  `is_right_answer` int(11) NOT NULL DEFAULT '0',
  `created_at` timestamp NULL DEFAULT NULL,
  `updated_at` timestamp NULL DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=latin1;

--
-- Dumping data for table `answer_examples`
--

INSERT INTO `answer_examples` (`id`, `question_example_id`, `description`, `is_right_answer`, `created_at`, `updated_at`) VALUES
(6, 2, '<!DOCTYPE html>\r\n<html>\r\n<head>\r\n</head>\r\n<body>\r\n<p>Rendah</p>\r\n</body>\r\n</html>', 1, '2019-03-09 07:44:38', '2019-03-09 07:44:38'),
(7, 2, '<!DOCTYPE html>\r\n<html>\r\n<head>\r\n</head>\r\n<body>\r\n<p>Pendek</p>\r\n</body>\r\n</html>', 0, '2019-03-09 07:44:38', '2019-03-09 07:44:38'),
(8, 2, '<!DOCTYPE html>\r\n<html>\r\n<head>\r\n</head>\r\n<body>\r\n<p>Panjang</p>\r\n</body>\r\n</html>', 0, '2019-03-09 07:44:38', '2019-03-09 07:44:38'),
(9, 2, '<!DOCTYPE html>\r\n<html>\r\n<head>\r\n</head>\r\n<body>\r\n<p>Kecil</p>\r\n</body>\r\n</html>', 0, '2019-03-09 07:44:38', '2019-03-09 07:44:38'),
(10, 2, '<!DOCTYPE html>\r\n<html>\r\n<head>\r\n</head>\r\n<body>\r\n<p>Besar</p>\r\n</body>\r\n</html>', 0, '2019-03-09 07:44:38', '2019-03-09 07:44:38'),
(11, 3, '<!DOCTYPE html>\r\n<html>\r\n<head>\r\n</head>\r\n<body>\r\n<p>Puisi</p>\r\n</body>\r\n</html>', 0, '2019-03-09 07:49:07', '2019-03-09 07:49:07'),
(12, 3, '<!DOCTYPE html>\r\n<html>\r\n<head>\r\n</head>\r\n<body>\r\n<p>Pantun</p>\r\n</body>\r\n</html>', 0, '2019-03-09 07:49:08', '2019-03-09 07:49:08'),
(13, 3, '<!DOCTYPE html>\r\n<html>\r\n<head>\r\n</head>\r\n<body>\r\n<p><span style=\"color: #626262; background-color: #ffffff;\">Prosa</span></p>\r\n</body>\r\n</html>', 1, '2019-03-09 07:49:08', '2019-03-09 07:49:08'),
(14, 3, '<!DOCTYPE html>\r\n<html>\r\n<head>\r\n</head>\r\n<body>\r\n<p>Cerita Rakyat</p>\r\n</body>\r\n</html>', 0, '2019-03-09 07:49:08', '2019-03-09 07:49:08'),
(15, 3, '<!DOCTYPE html>\r\n<html>\r\n<head>\r\n</head>\r\n<body>\r\n<p>Drama</p>\r\n</body>\r\n</html>', 0, '2019-03-09 07:49:08', '2019-03-09 07:49:08'),
(16, 4, '<!DOCTYPE html>\r\n<html>\r\n<head>\r\n</head>\r\n<body>\r\n<p>Serakah</p>\r\n</body>\r\n</html>', 0, '2019-03-16 06:57:56', '2019-03-16 06:57:56'),
(17, 4, '<!DOCTYPE html>\r\n<html>\r\n<head>\r\n</head>\r\n<body>\r\n<p>Gegabah</p>\r\n</body>\r\n</html>', 1, '2019-03-16 06:57:56', '2019-03-16 06:57:56'),
(18, 4, '<!DOCTYPE html>\r\n<html>\r\n<head>\r\n</head>\r\n<body>\r\n<p>Kuat</p>\r\n</body>\r\n</html>', 0, '2019-03-16 06:57:56', '2019-03-16 06:57:56'),
(19, 4, '<!DOCTYPE html>\r\n<html>\r\n<head>\r\n</head>\r\n<body>\r\n<p>Lemah</p>\r\n</body>\r\n</html>', 0, '2019-03-16 06:57:57', '2019-03-16 06:57:57'),
(20, 4, '<!DOCTYPE html>\r\n<html>\r\n<head>\r\n</head>\r\n<body>\r\n<p>Cepat</p>\r\n</body>\r\n</html>', 0, '2019-03-16 06:57:57', '2019-03-16 06:57:57');

-- --------------------------------------------------------

--
-- Table structure for table `courses`
--

CREATE TABLE `courses` (
  `id` int(11) NOT NULL,
  `name` varchar(255) NOT NULL,
  `created_at` timestamp NULL DEFAULT NULL,
  `updated_at` timestamp NULL DEFAULT NULL,
  `course_group_id` int(11) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=latin1;

--
-- Dumping data for table `courses`
--

INSERT INTO `courses` (`id`, `name`, `created_at`, `updated_at`, `course_group_id`) VALUES
(2, 'Matematika', '2018-12-15 09:08:59', '2019-03-20 01:38:28', 4),
(3, 'Bahasa Indonesia', '2018-12-15 15:22:02', '2019-03-20 01:38:04', 5),
(4, 'Biologi', '2018-12-15 15:43:57', '2019-03-20 01:38:10', 1),
(5, 'Fisika', '2018-12-23 11:36:30', '2019-03-20 01:38:17', 1),
(6, 'Kimia', '2018-12-23 11:36:50', '2019-03-20 01:38:22', 1),
(7, 'Bahasa Inggris', '2019-03-20 01:38:41', '2019-03-20 01:38:41', 5),
(8, 'Geografi', '2019-03-20 01:38:53', '2019-03-20 01:38:53', 3),
(9, 'Ekonomi', '2019-03-20 09:07:41', '2019-03-20 09:07:41', 3);

-- --------------------------------------------------------

--
-- Table structure for table `course_configs`
--

CREATE TABLE `course_configs` (
  `id` int(11) NOT NULL,
  `course_id` int(11) NOT NULL,
  `max_time` int(11) DEFAULT NULL,
  `max_question` int(11) DEFAULT NULL,
  `created_at` timestamp NULL DEFAULT NULL,
  `updated_at` timestamp NULL DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=latin1;

--
-- Dumping data for table `course_configs`
--

INSERT INTO `course_configs` (`id`, `course_id`, `max_time`, `max_question`, `created_at`, `updated_at`) VALUES
(1, 4, 60, 10, '2019-02-09 11:18:58', '2019-02-09 11:59:37'),
(2, 3, 30, 5, '2019-02-09 11:41:29', '2019-03-07 05:25:52'),
(3, 5, 90, 20, '2019-02-09 11:44:53', '2019-02-09 11:44:53'),
(4, 6, 60, 40, '2019-02-09 11:59:57', '2019-02-09 11:59:57'),
(5, 2, 60, 20, '2019-02-09 12:00:11', '2019-02-09 12:00:11');

-- --------------------------------------------------------

--
-- Table structure for table `course_groups`
--

CREATE TABLE `course_groups` (
  `id` int(11) NOT NULL,
  `name` varchar(45) NOT NULL,
  `created_at` timestamp NULL DEFAULT NULL,
  `updated_at` timestamp NULL DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=latin1;

--
-- Dumping data for table `course_groups`
--

INSERT INTO `course_groups` (`id`, `name`, `created_at`, `updated_at`) VALUES
(1, 'IPA', '2019-03-20 01:22:29', '2019-03-20 01:22:29'),
(3, 'IPS', '2019-03-20 01:24:06', '2019-03-20 01:24:06'),
(4, 'Matematika', '2019-03-20 01:24:13', '2019-03-20 01:24:13'),
(5, 'Bahasa', '2019-03-20 01:24:23', '2019-03-20 01:24:23');

-- --------------------------------------------------------

--
-- Table structure for table `dificulties`
--

CREATE TABLE `dificulties` (
  `id` int(11) NOT NULL,
  `name` varchar(45) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=latin1;

--
-- Dumping data for table `dificulties`
--

INSERT INTO `dificulties` (`id`, `name`) VALUES
(1, 'Mudah'),
(2, 'Sedang'),
(3, 'Sulit');

-- --------------------------------------------------------

--
-- Table structure for table `distincties`
--

CREATE TABLE `distincties` (
  `id` int(11) NOT NULL,
  `name` varchar(45) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=latin1;

--
-- Dumping data for table `distincties`
--

INSERT INTO `distincties` (`id`, `name`) VALUES
(1, 'Rendah'),
(2, 'Sedang'),
(3, 'Tinggi');

-- --------------------------------------------------------

--
-- Table structure for table `questions`
--

CREATE TABLE `questions` (
  `id` int(11) NOT NULL,
  `course_id` int(11) NOT NULL,
  `code` varchar(45) DEFAULT NULL,
  `description` longtext NOT NULL,
  `created_at` timestamp NULL DEFAULT NULL,
  `updated_at` timestamp NULL DEFAULT NULL,
  `level` float DEFAULT NULL,
  `dificulty_id` int(11) DEFAULT NULL,
  `distincty_id` int(11) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=latin1;

--
-- Dumping data for table `questions`
--

INSERT INTO `questions` (`id`, `course_id`, `code`, `description`, `created_at`, `updated_at`, `level`, `dificulty_id`, `distincty_id`) VALUES
(7, 2, 'mtk001', '<!DOCTYPE html>\r\n<html>\r\n<head>\r\n</head>\r\n<body>\r\n<p>berapakah 10 x 10 ?</p>\r\n</body>\r\n</html>', '2018-12-15 15:29:28', '2018-12-23 11:37:21', NULL, NULL, NULL),
(8, 2, 'mtk002', '<!DOCTYPE html>\r\n<html>\r\n<head>\r\n</head>\r\n<body>\r\n<p>Alat&nbsp;untuk mengetik di computer ialah ...</p>\r\n</body>\r\n</html>', '2018-12-18 11:33:01', '2018-12-23 05:53:49', NULL, NULL, NULL),
(9, 3, 'bin001', '<!DOCTYPE html>\r\n<html>\r\n<head>\r\n</head>\r\n<body>\r\n<p>Dehidrasi = ...</p>\r\n</body>\r\n</html>', '2018-12-23 11:48:26', '2019-02-24 08:49:05', 1, NULL, NULL),
(10, 3, 'bin002', '<!DOCTYPE html>\r\n<html>\r\n<head>\r\n</head>\r\n<body>\r\n<p>Nomadik &gt;&lt; ...</p>\r\n</body>\r\n</html>', '2018-12-23 11:54:23', '2019-02-24 08:37:05', 1, NULL, NULL),
(11, 4, NULL, '<!DOCTYPE html>\r\n<html>\r\n<head>\r\n</head>\r\n<body>\r\n<p><strong>Perhatikan gambar berikut ini</strong></p>\r\n<p><strong><img style=\"max-width: 100%; height: auto; border-width: 0px; border-image-width: initial; width: 600px;\" title=\"ekskresi.png\" src=\"https://blog.ruangguru.com/hs-fs/hubfs/ekskresi.png?width=600&amp;name=ekskresi.png\" sizes=\"(max-width: 600px) 100vw, 600px\" srcset=\"https://blog.ruangguru.com/hs-fs/hubfs/ekskresi.png?width=300&amp;name=ekskresi.png 300w, https://blog.ruangguru.com/hs-fs/hubfs/ekskresi.png?width=600&amp;name=ekskresi.png 600w, https://blog.ruangguru.com/hs-fs/hubfs/ekskresi.png?width=900&amp;name=ekskresi.png 900w, https://blog.ruangguru.com/hs-fs/hubfs/ekskresi.png?width=1200&amp;name=ekskresi.png 1200w, https://blog.ruangguru.com/hs-fs/hubfs/ekskresi.png?width=1500&amp;name=ekskresi.png 1500w, https://blog.ruangguru.com/hs-fs/hubfs/ekskresi.png?width=1800&amp;name=ekskresi.png 1800w\" alt=\"ekskresi.png\" width=\"600\" data-constrained=\"true\" /></strong></p>\r\n<p>Salah satu proses pembentukan urin, terjadi proses penambahan zat-zat sisa yang tidak dibutuhkan oleh tubuh, misalnya urea. Proses itu berlangsung di dalam organ....</p>\r\n</body>\r\n</html>', '2018-12-23 11:56:12', '2018-12-23 11:56:12', NULL, NULL, NULL),
(12, 4, 'BIO001', '<!DOCTYPE html>\r\n<html>\r\n<head>\r\n</head>\r\n<body>\r\n<p>Penggolongan organisme dengan menggunakan klasifikasi alami menggunakan dasar persamaan dan perbedaan...</p>\r\n</body>\r\n</html>', '2018-12-23 12:00:12', '2019-03-03 11:38:13', NULL, NULL, NULL),
(13, 6, NULL, '<!DOCTYPE html>\r\n<html>\r\n<head>\r\n</head>\r\n<body>\r\n<p>Indonesia merdeka pada tanggal berapa ?</p>\r\n</body>\r\n</html>', '2018-12-23 12:04:15', '2018-12-23 12:04:15', NULL, NULL, NULL),
(14, 6, NULL, '<!DOCTYPE html>\r\n<html>\r\n<head>\r\n</head>\r\n<body>\r\n<p>Jepang mulai menjajah Indonesia pada tahun ?</p>\r\n</body>\r\n</html>', '2018-12-23 12:06:49', '2018-12-23 12:06:49', NULL, NULL, NULL),
(15, 5, NULL, '<!DOCTYPE html>\r\n<html>\r\n<head>\r\n</head>\r\n<body>\r\n<p>Bola basket diciptakan oleh ?</p>\r\n</body>\r\n</html>', '2018-12-23 12:09:56', '2018-12-23 12:09:56', NULL, NULL, NULL),
(16, 5, NULL, '<!DOCTYPE html>\r\n<html>\r\n<head>\r\n</head>\r\n<body>\r\n<p>Lama permainan sepak bola normal adalah ...</p>\r\n</body>\r\n</html>', '2018-12-23 12:11:30', '2018-12-23 12:11:30', NULL, NULL, NULL),
(17, 3, 'bin003', '<!DOCTYPE html>\r\n<html>\r\n<head>\r\n</head>\r\n<body>\r\n<p>(1)Cuaca di kota Padang sampai pada beberapa hari ke depan sangatlah tidak bersahabat. (2) hal tersebut berdasarkan pada data yang dirilis oleh BMKG yang menyatakan bahwa kota tersebut akan terus diguyur hujan pada bulan Februari. (3) Kondisi tersebut cukup menyulitkan warga masyarakat. (4) mengingat hujan yang seringkali berlangsung selama berhari-hari, wali kota Padang menghimbau agar warganya sedia jaz hujan untuk menghadapi aktivitas di bulan ini. (5) Wali kota menambahkan bahwa hujan jangan sampai menghambat produktivitas warga.</p>\r\n<p>Kalimat fakta ditunjukkan pada kalimat no...</p>\r\n</body>\r\n</html>', '2019-02-24 08:56:36', '2019-03-16 09:21:00', 1.5, 2, NULL),
(18, 3, 'bin004', '<!DOCTYPE html>\r\n<html>\r\n<head>\r\n</head>\r\n<body>\r\n<p style=\"margin-top: 0px; margin-bottom: 1rem; color: #212529; font-family: Nunito, sans-serif; font-size: 14.4px; background-color: #ffffff;\">(1)Cuaca di kota Padang sampai pada beberapa hari ke depan sangatlah tidak bersahabat. (2) hal tersebut berdasarkan pada data yang dirilis oleh BMKG yang menyatakan bahwa kota tersebut akan terus diguyur hujan pada bulan Februari. (3) Kondisi tersebut cukup menyulitkan warga masyarakat. (4) mengingat hujan yang seringkali berlangsung selama berhari-hari, wali kota Padang menghimbau agar warganya sedia jaz hujan untuk menghadapi aktivitas di bulan ini. (5) Wali kota menambahkan bahwa hujan jangan sampai menghambat produktivitas warga.</p>\r\n<p style=\"margin-top: 0px; margin-bottom: 1rem; color: #212529; font-family: Nunito, sans-serif; font-size: 14.4px; background-color: #ffffff;\">Kalimat opini ditunjukkan pada kalimat no...</p>\r\n</body>\r\n</html>', '2019-02-24 09:34:31', '2019-02-24 09:34:31', 1.5, NULL, NULL),
(19, 3, 'bin005', '<!DOCTYPE html>\r\n<html>\r\n<head>\r\n</head>\r\n<body>\r\n<p>di bawah ini contoh penulisan alamat pada surat dinas yang benar ialah &hellip;</p>\r\n</body>\r\n</html>', '2019-02-24 09:36:22', '2019-03-16 09:21:14', 2, 3, NULL),
(20, 3, 'BIND006', '<!DOCTYPE html>\r\n<html>\r\n<head>\r\n</head>\r\n<body>\r\n<p>Rangkaian peristiwa dan konflik yang menggerakkan jalan cerita disebut ..</p>\r\n</body>\r\n</html>', '2019-03-16 07:31:57', '2019-03-16 07:37:05', 1, 1, NULL),
(21, 7, 'BING001', '<!DOCTYPE html>\r\n<html>\r\n<head>\r\n</head>\r\n<body>\r\n<p>&nbsp;I and my friends &hellip; in the library. We read some books</p>\r\n</body>\r\n</html>', '2019-03-20 01:43:52', '2019-03-21 09:53:07', -1.28, 1, 1),
(22, 7, 'BING002', '<!DOCTYPE html>\r\n<html>\r\n<head>\r\n</head>\r\n<body>\r\n<p>&nbsp;</p>\r\n<table style=\"border-collapse: collapse; width: 43.0383%;\" border=\"1\">\r\n<tbody>\r\n<tr>\r\n<td style=\"width: 16.0295%; text-align: center;\">Infinitive (Verb 1/ V1)</td>\r\n<td style=\"width: 25.6874%; text-align: center;\">Past Tense (Verb 2/ V2)</td>\r\n<td style=\"width: 19.808%; text-align: center;\">Past Participle (Verb 3/ V3)</td>\r\n</tr>\r\n<tr>\r\n<td style=\"width: 16.0295%;\">give</td>\r\n<td style=\"width: 25.6874%;\">gave</td>\r\n<td style=\"width: 19.808%;\">given</td>\r\n</tr>\r\n<tr>\r\n<td style=\"width: 16.0295%;\">get</td>\r\n<td style=\"width: 25.6874%;\">...</td>\r\n<td style=\"width: 19.808%;\">gotten</td>\r\n</tr>\r\n</tbody>\r\n</table>\r\n</body>\r\n</html>', '2019-03-20 06:34:45', '2019-03-21 09:51:51', 1.8, 3, 3),
(23, 7, 'BING003', '<!DOCTYPE html>\r\n<html>\r\n<head>\r\n</head>\r\n<body>\r\n<p><img src=\"https://blog.ruangguru.com/hs-fs/hubfs/1-405577069079.png?width=149&amp;name=1-405577069079.png\" alt=\"latihan soal UN bahasa inggris SMP\" /></p>\r\n<p>The notice above means ...</p>\r\n</body>\r\n</html>', '2019-03-20 07:03:25', '2019-03-21 09:51:27', 0.6, 2, 1);

-- --------------------------------------------------------

--
-- Table structure for table `question_examples`
--

CREATE TABLE `question_examples` (
  `id` int(11) NOT NULL,
  `code` varchar(45) DEFAULT NULL,
  `description` longtext NOT NULL,
  `created_at` timestamp NULL DEFAULT NULL,
  `updated_at` timestamp NULL DEFAULT NULL,
  `level` float DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=latin1;

--
-- Dumping data for table `question_examples`
--

INSERT INTO `question_examples` (`id`, `code`, `description`, `created_at`, `updated_at`, `level`) VALUES
(2, 'BINDL002', '<!DOCTYPE html>\r\n<html>\r\n<head>\r\n</head>\r\n<body>\r\n<p>Lawan kata dari <strong>Tinggi</strong> adalah ...</p>\r\n</body>\r\n</html>', '2019-03-09 07:44:37', '2019-03-09 07:44:37', 2),
(3, 'BINDL003', '<!DOCTYPE html>\r\n<html>\r\n<head>\r\n</head>\r\n<body>\r\n<p>Karangan yang tidak terikat bait dan rima disebut ...</p>\r\n</body>\r\n</html>', '2019-03-09 07:49:07', '2019-03-09 07:49:07', 2.5),
(4, 'BINDL001', '<!DOCTYPE html>\r\n<html>\r\n<head>\r\n</head>\r\n<body>\r\n<p><span style=\"color: #212529; font-family: Nunito, sans-serif; font-size: 14.4px; background-color: #ffffff;\">Persamaan arti dari kata&nbsp;</span><span style=\"font-weight: bolder; color: #212529; font-family: Nunito, sans-serif; font-size: 14.4px; background-color: #ffffff;\">Ceroboh</span><span style=\"color: #212529; font-family: Nunito, sans-serif; font-size: 14.4px; background-color: #ffffff;\">&nbsp;adalah...</span></p>\r\n</body>\r\n</html>', '2019-03-16 06:57:56', '2019-03-16 06:57:56', 1);

-- --------------------------------------------------------

--
-- Table structure for table `roles`
--

CREATE TABLE `roles` (
  `id` int(11) NOT NULL,
  `name` varchar(45) NOT NULL,
  `created_at` timestamp NULL DEFAULT NULL,
  `updated_at` timestamp NULL DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=latin1;

--
-- Dumping data for table `roles`
--

INSERT INTO `roles` (`id`, `name`, `created_at`, `updated_at`) VALUES
(1, 'Admin', '2018-12-14 02:30:33', '2018-12-14 02:30:33');

-- --------------------------------------------------------

--
-- Table structure for table `tests`
--

CREATE TABLE `tests` (
  `id` int(11) NOT NULL,
  `user_id` int(11) NOT NULL,
  `score` int(11) DEFAULT NULL,
  `course_id` int(11) DEFAULT NULL,
  `created_at` timestamp NULL DEFAULT NULL,
  `updated_at` timestamp NULL DEFAULT NULL,
  `right_answer` int(11) DEFAULT NULL,
  `wrong_answer` int(11) DEFAULT NULL,
  `answered` int(11) DEFAULT NULL,
  `pass` int(11) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=latin1;

--
-- Dumping data for table `tests`
--

INSERT INTO `tests` (`id`, `user_id`, `score`, `course_id`, `created_at`, `updated_at`, `right_answer`, `wrong_answer`, `answered`, `pass`) VALUES
(1, 2, 80, 3, '2019-03-09 06:50:45', '2019-03-09 06:51:57', 4, 1, 5, NULL),
(2, 2, 0, 3, '2019-03-10 04:20:20', '2019-03-10 04:22:52', 0, 5, 5, NULL),
(3, 2, 0, 3, '2019-03-10 04:22:52', '2019-03-10 04:25:23', 0, 5, 5, NULL),
(4, 2, 0, 3, '2019-03-10 04:25:24', '2019-03-10 04:28:33', 0, 5, 5, NULL),
(5, 2, 0, 3, '2019-03-10 04:28:34', '2019-03-10 04:31:34', 0, 5, 5, NULL),
(6, 2, 0, 3, '2019-03-10 04:31:34', '2019-03-10 04:34:46', 0, 5, 5, NULL),
(7, 2, 0, 3, '2019-03-10 04:34:46', '2019-03-10 04:37:17', 0, 5, 5, NULL),
(8, 2, 0, 3, '2019-03-10 04:37:17', '2019-03-10 04:39:49', 0, 5, 5, NULL),
(9, 2, 0, 3, '2019-03-10 04:39:49', '2019-03-10 04:42:21', 0, 5, 5, NULL),
(10, 2, 0, 3, '2019-03-10 04:42:24', '2019-03-10 04:44:55', 0, 5, 5, NULL),
(11, 2, 0, 3, '2019-03-10 04:44:56', '2019-03-10 04:47:27', 0, 5, 5, NULL),
(12, 2, 0, 3, '2019-03-10 04:47:28', '2019-03-10 05:19:10', 0, 5, 5, NULL),
(13, 2, 0, 3, '2019-03-10 05:19:11', '2019-03-10 05:21:45', 0, 5, 5, NULL),
(14, 2, 0, 3, '2019-03-10 05:21:45', '2019-03-10 05:24:19', 0, 5, 5, NULL),
(15, 2, 0, 3, '2019-03-10 05:24:19', '2019-03-10 05:26:51', 0, 5, 5, NULL),
(16, 2, 0, 3, '2019-03-10 05:26:52', '2019-03-10 06:47:06', 0, 5, 5, NULL),
(17, 2, 100, 3, '2019-03-16 09:21:41', '2019-03-16 09:22:15', 2, 0, 2, NULL),
(18, 2, 0, 3, '2019-03-20 09:10:56', '2019-03-20 09:13:44', 0, 2, 2, NULL);

-- --------------------------------------------------------

--
-- Table structure for table `test_answers`
--

CREATE TABLE `test_answers` (
  `id` int(11) NOT NULL,
  `test_id` int(11) NOT NULL,
  `question_id` int(11) NOT NULL,
  `answer_id` int(11) DEFAULT NULL,
  `created_at` timestamp NULL DEFAULT NULL,
  `updated_at` timestamp NULL DEFAULT NULL,
  `is_example` int(11) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=latin1;

--
-- Dumping data for table `test_answers`
--

INSERT INTO `test_answers` (`id`, `test_id`, `question_id`, `answer_id`, `created_at`, `updated_at`, `is_example`) VALUES
(1, 1, 9, NULL, '2019-03-09 06:51:18', '2019-03-09 06:51:18', NULL),
(2, 1, 10, 19, '2019-03-09 06:51:32', '2019-03-09 06:51:32', NULL),
(3, 1, 18, 60, '2019-03-09 06:51:45', '2019-03-09 06:51:45', NULL),
(4, 1, 19, 63, '2019-03-09 06:51:50', '2019-03-09 06:51:50', NULL),
(5, 1, 17, 54, '2019-03-09 06:51:56', '2019-03-09 06:51:56', NULL),
(6, 2, 9, NULL, '2019-03-10 04:20:50', '2019-03-10 04:20:50', NULL),
(7, 2, 10, NULL, '2019-03-10 04:21:20', '2019-03-10 04:21:20', NULL),
(8, 2, 17, NULL, '2019-03-10 04:21:50', '2019-03-10 04:21:50', NULL),
(9, 2, 19, NULL, '2019-03-10 04:22:21', '2019-03-10 04:22:21', NULL),
(10, 2, 18, NULL, '2019-03-10 04:22:51', '2019-03-10 04:22:51', NULL),
(11, 3, 10, NULL, '2019-03-10 04:23:22', '2019-03-10 04:23:22', NULL),
(12, 3, 17, NULL, '2019-03-10 04:23:53', '2019-03-10 04:23:53', NULL),
(13, 3, 19, NULL, '2019-03-10 04:24:23', '2019-03-10 04:24:23', NULL),
(14, 3, 18, NULL, '2019-03-10 04:24:53', '2019-03-10 04:24:53', NULL),
(15, 3, 9, NULL, '2019-03-10 04:25:23', '2019-03-10 04:25:23', NULL),
(16, 4, 10, NULL, '2019-03-10 04:25:54', '2019-03-10 04:25:54', NULL),
(17, 4, 18, NULL, '2019-03-10 04:26:42', '2019-03-10 04:26:42', NULL),
(18, 4, 19, NULL, '2019-03-10 04:27:30', '2019-03-10 04:27:30', NULL),
(19, 4, 17, NULL, '2019-03-10 04:28:01', '2019-03-10 04:28:01', NULL),
(20, 4, 9, NULL, '2019-03-10 04:28:33', '2019-03-10 04:28:33', NULL),
(21, 5, 10, NULL, '2019-03-10 04:29:05', '2019-03-10 04:29:05', NULL),
(22, 5, 17, NULL, '2019-03-10 04:29:36', '2019-03-10 04:29:36', NULL),
(23, 5, 19, NULL, '2019-03-10 04:30:07', '2019-03-10 04:30:07', NULL),
(24, 5, 18, NULL, '2019-03-10 04:30:37', '2019-03-10 04:30:37', NULL),
(25, 5, 9, NULL, '2019-03-10 04:31:33', '2019-03-10 04:31:33', NULL),
(26, 6, 10, NULL, '2019-03-10 04:32:04', '2019-03-10 04:32:04', NULL),
(27, 6, 18, NULL, '2019-03-10 04:32:54', '2019-03-10 04:32:54', NULL),
(28, 6, 19, NULL, '2019-03-10 04:33:40', '2019-03-10 04:33:40', NULL),
(29, 6, 17, NULL, '2019-03-10 04:34:15', '2019-03-10 04:34:15', NULL),
(30, 6, 9, NULL, '2019-03-10 04:34:45', '2019-03-10 04:34:45', NULL),
(31, 7, 9, NULL, '2019-03-10 04:35:16', '2019-03-10 04:35:16', NULL),
(32, 7, 10, NULL, '2019-03-10 04:35:46', '2019-03-10 04:35:46', NULL),
(33, 7, 18, NULL, '2019-03-10 04:36:16', '2019-03-10 04:36:16', NULL),
(34, 7, 19, NULL, '2019-03-10 04:36:46', '2019-03-10 04:36:46', NULL),
(35, 7, 17, NULL, '2019-03-10 04:37:17', '2019-03-10 04:37:17', NULL),
(36, 8, 10, NULL, '2019-03-10 04:37:48', '2019-03-10 04:37:48', NULL),
(37, 8, 18, NULL, '2019-03-10 04:38:18', '2019-03-10 04:38:18', NULL),
(38, 8, 19, NULL, '2019-03-10 04:38:48', '2019-03-10 04:38:48', NULL),
(39, 8, 17, NULL, '2019-03-10 04:39:19', '2019-03-10 04:39:19', NULL),
(40, 8, 9, NULL, '2019-03-10 04:39:49', '2019-03-10 04:39:49', NULL),
(41, 9, 9, NULL, '2019-03-10 04:40:19', '2019-03-10 04:40:19', NULL),
(42, 9, 10, NULL, '2019-03-10 04:40:50', '2019-03-10 04:40:50', NULL),
(43, 9, 18, NULL, '2019-03-10 04:41:20', '2019-03-10 04:41:20', NULL),
(44, 9, 19, NULL, '2019-03-10 04:41:50', '2019-03-10 04:41:50', NULL),
(45, 9, 17, NULL, '2019-03-10 04:42:20', '2019-03-10 04:42:20', NULL),
(46, 10, 10, NULL, '2019-03-10 04:42:54', '2019-03-10 04:42:54', NULL),
(47, 10, 18, NULL, '2019-03-10 04:43:24', '2019-03-10 04:43:24', NULL),
(48, 10, 19, NULL, '2019-03-10 04:43:55', '2019-03-10 04:43:55', NULL),
(49, 10, 17, NULL, '2019-03-10 04:44:25', '2019-03-10 04:44:25', NULL),
(50, 10, 9, NULL, '2019-03-10 04:44:55', '2019-03-10 04:44:55', NULL),
(51, 11, 10, NULL, '2019-03-10 04:45:27', '2019-03-10 04:45:27', NULL),
(52, 11, 17, NULL, '2019-03-10 04:45:57', '2019-03-10 04:45:57', NULL),
(53, 11, 19, NULL, '2019-03-10 04:46:27', '2019-03-10 04:46:27', NULL),
(54, 11, 18, NULL, '2019-03-10 04:46:57', '2019-03-10 04:46:57', NULL),
(55, 11, 9, NULL, '2019-03-10 04:47:27', '2019-03-10 04:47:27', NULL),
(56, 12, 9, NULL, '2019-03-10 04:47:59', '2019-03-10 04:47:59', NULL),
(57, 12, 10, NULL, '2019-03-10 04:48:29', '2019-03-10 04:48:29', NULL),
(58, 12, 17, NULL, '2019-03-10 04:49:00', '2019-03-10 04:49:00', NULL),
(59, 12, 19, NULL, '2019-03-10 05:18:34', '2019-03-10 05:18:34', NULL),
(60, 12, 18, NULL, '2019-03-10 05:19:10', '2019-03-10 05:19:10', NULL),
(61, 13, 9, NULL, '2019-03-10 05:19:41', '2019-03-10 05:19:41', NULL),
(62, 13, 10, NULL, '2019-03-10 05:20:12', '2019-03-10 05:20:12', NULL),
(63, 13, 17, NULL, '2019-03-10 05:20:43', '2019-03-10 05:20:43', NULL),
(64, 13, 19, NULL, '2019-03-10 05:21:13', '2019-03-10 05:21:13', NULL),
(65, 13, 18, NULL, '2019-03-10 05:21:44', '2019-03-10 05:21:44', NULL),
(66, 14, 10, NULL, '2019-03-10 05:22:15', '2019-03-10 05:22:15', NULL),
(67, 14, 18, NULL, '2019-03-10 05:22:46', '2019-03-10 05:22:46', NULL),
(68, 14, 19, NULL, '2019-03-10 05:23:17', '2019-03-10 05:23:17', NULL),
(69, 14, 17, NULL, '2019-03-10 05:23:47', '2019-03-10 05:23:47', NULL),
(70, 14, 9, NULL, '2019-03-10 05:24:18', '2019-03-10 05:24:18', NULL),
(71, 15, 9, NULL, '2019-03-10 05:24:50', '2019-03-10 05:24:50', NULL),
(72, 15, 10, NULL, '2019-03-10 05:25:20', '2019-03-10 05:25:20', NULL),
(73, 15, 18, NULL, '2019-03-10 05:25:50', '2019-03-10 05:25:50', NULL),
(74, 15, 19, NULL, '2019-03-10 05:26:21', '2019-03-10 05:26:21', NULL),
(75, 15, 17, NULL, '2019-03-10 05:26:51', '2019-03-10 05:26:51', NULL),
(76, 16, 10, NULL, '2019-03-10 05:27:22', '2019-03-10 05:27:22', NULL),
(77, 16, 18, NULL, '2019-03-10 06:46:03', '2019-03-10 06:46:03', NULL),
(78, 16, 19, NULL, '2019-03-10 06:46:33', '2019-03-10 06:46:33', NULL),
(79, 16, 17, NULL, '2019-03-10 06:47:01', '2019-03-10 06:47:01', NULL),
(80, 16, 9, 15, '2019-03-10 06:47:05', '2019-03-10 06:47:05', NULL),
(81, 17, 20, 70, '2019-03-16 09:21:46', '2019-03-16 09:21:46', 1),
(82, 17, 17, 54, '2019-03-16 09:21:58', '2019-03-16 09:21:58', 1),
(83, 17, 19, 63, '2019-03-16 09:22:07', '2019-03-16 09:22:07', 1),
(84, 17, 18, 60, '2019-03-16 09:22:11', '2019-03-16 09:22:11', NULL),
(85, 17, 10, 19, '2019-03-16 09:22:15', '2019-03-16 09:22:15', NULL),
(86, 18, 20, 70, '2019-03-20 09:11:08', '2019-03-20 09:11:08', 1),
(87, 18, 17, NULL, '2019-03-20 09:11:38', '2019-03-20 09:11:38', 1),
(88, 18, 19, NULL, '2019-03-20 09:12:09', '2019-03-20 09:12:09', 1),
(89, 18, 18, NULL, '2019-03-20 09:12:40', '2019-03-20 09:12:40', NULL),
(90, 18, 10, 19, '2019-03-20 09:13:08', '2019-03-20 09:13:08', NULL);

-- --------------------------------------------------------

--
-- Table structure for table `test_questions`
--

CREATE TABLE `test_questions` (
  `id` int(11) NOT NULL,
  `test_id` int(11) DEFAULT NULL,
  `question_id` int(11) DEFAULT NULL,
  `number` int(11) DEFAULT NULL,
  `created_at` timestamp NULL DEFAULT NULL,
  `updated_at` timestamp NULL DEFAULT NULL,
  `is_example` int(11) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=latin1;

--
-- Dumping data for table `test_questions`
--

INSERT INTO `test_questions` (`id`, `test_id`, `question_id`, `number`, `created_at`, `updated_at`, `is_example`) VALUES
(1, 1, 9, 1, '2019-03-09 06:50:45', '2019-03-09 06:50:45', NULL),
(2, 1, 10, 2, '2019-03-09 06:51:19', '2019-03-09 06:51:19', NULL),
(3, 1, 18, 3, '2019-03-09 06:51:32', '2019-03-09 06:51:32', NULL),
(4, 1, 19, 4, '2019-03-09 06:51:45', '2019-03-09 06:51:45', NULL),
(5, 1, 17, 5, '2019-03-09 06:51:50', '2019-03-09 06:51:50', NULL),
(6, 2, 9, 1, '2019-03-10 04:20:20', '2019-03-10 04:20:20', NULL),
(7, 2, 10, 2, '2019-03-10 04:20:50', '2019-03-10 04:20:50', NULL),
(8, 2, 17, 3, '2019-03-10 04:21:20', '2019-03-10 04:21:20', NULL),
(9, 2, 19, 4, '2019-03-10 04:21:50', '2019-03-10 04:21:50', NULL),
(10, 2, 18, 5, '2019-03-10 04:22:21', '2019-03-10 04:22:21', NULL),
(11, 3, 10, 1, '2019-03-10 04:22:52', '2019-03-10 04:22:52', NULL),
(12, 3, 17, 2, '2019-03-10 04:23:23', '2019-03-10 04:23:23', NULL),
(13, 3, 19, 3, '2019-03-10 04:23:53', '2019-03-10 04:23:53', NULL),
(14, 3, 18, 4, '2019-03-10 04:24:23', '2019-03-10 04:24:23', NULL),
(15, 3, 9, 5, '2019-03-10 04:24:53', '2019-03-10 04:24:53', NULL),
(16, 4, 10, 1, '2019-03-10 04:25:24', '2019-03-10 04:25:24', NULL),
(17, 4, 18, 2, '2019-03-10 04:25:54', '2019-03-10 04:25:54', NULL),
(18, 4, 19, 3, '2019-03-10 04:27:00', '2019-03-10 04:27:00', NULL),
(19, 4, 17, 4, '2019-03-10 04:27:31', '2019-03-10 04:27:31', NULL),
(20, 4, 9, 5, '2019-03-10 04:28:02', '2019-03-10 04:28:02', NULL),
(21, 5, 10, 1, '2019-03-10 04:28:35', '2019-03-10 04:28:35', NULL),
(22, 5, 17, 2, '2019-03-10 04:29:06', '2019-03-10 04:29:06', NULL),
(23, 5, 19, 3, '2019-03-10 04:29:36', '2019-03-10 04:29:36', NULL),
(24, 5, 18, 4, '2019-03-10 04:30:07', '2019-03-10 04:30:07', NULL),
(25, 5, 9, 5, '2019-03-10 04:30:37', '2019-03-10 04:30:37', NULL),
(26, 6, 10, 1, '2019-03-10 04:31:34', '2019-03-10 04:31:34', NULL),
(27, 6, 18, 2, '2019-03-10 04:32:04', '2019-03-10 04:32:04', NULL),
(28, 6, 19, 3, '2019-03-10 04:32:55', '2019-03-10 04:32:55', NULL),
(29, 6, 17, 4, '2019-03-10 04:33:40', '2019-03-10 04:33:40', NULL),
(30, 6, 9, 5, '2019-03-10 04:34:15', '2019-03-10 04:34:15', NULL),
(31, 7, 9, 1, '2019-03-10 04:34:46', '2019-03-10 04:34:46', NULL),
(32, 7, 10, 2, '2019-03-10 04:35:16', '2019-03-10 04:35:16', NULL),
(33, 7, 18, 3, '2019-03-10 04:35:46', '2019-03-10 04:35:46', NULL),
(34, 7, 19, 4, '2019-03-10 04:36:16', '2019-03-10 04:36:16', NULL),
(35, 7, 17, 5, '2019-03-10 04:36:47', '2019-03-10 04:36:47', NULL),
(36, 8, 10, 1, '2019-03-10 04:37:17', '2019-03-10 04:37:17', NULL),
(37, 8, 18, 2, '2019-03-10 04:37:48', '2019-03-10 04:37:48', NULL),
(38, 8, 19, 3, '2019-03-10 04:38:18', '2019-03-10 04:38:18', NULL),
(39, 8, 17, 4, '2019-03-10 04:38:48', '2019-03-10 04:38:48', NULL),
(40, 8, 9, 5, '2019-03-10 04:39:19', '2019-03-10 04:39:19', NULL),
(41, 9, 9, 1, '2019-03-10 04:39:49', '2019-03-10 04:39:49', NULL),
(42, 9, 10, 2, '2019-03-10 04:40:20', '2019-03-10 04:40:20', NULL),
(43, 9, 18, 3, '2019-03-10 04:40:50', '2019-03-10 04:40:50', NULL),
(44, 9, 19, 4, '2019-03-10 04:41:20', '2019-03-10 04:41:20', NULL),
(45, 9, 17, 5, '2019-03-10 04:41:50', '2019-03-10 04:41:50', NULL),
(46, 10, 10, 1, '2019-03-10 04:42:24', '2019-03-10 04:42:24', NULL),
(47, 10, 18, 2, '2019-03-10 04:42:54', '2019-03-10 04:42:54', NULL),
(48, 10, 19, 3, '2019-03-10 04:43:25', '2019-03-10 04:43:25', NULL),
(49, 10, 17, 4, '2019-03-10 04:43:55', '2019-03-10 04:43:55', NULL),
(50, 10, 9, 5, '2019-03-10 04:44:25', '2019-03-10 04:44:25', NULL),
(51, 11, 10, 1, '2019-03-10 04:44:56', '2019-03-10 04:44:56', NULL),
(52, 11, 17, 2, '2019-03-10 04:45:27', '2019-03-10 04:45:27', NULL),
(53, 11, 19, 3, '2019-03-10 04:45:57', '2019-03-10 04:45:57', NULL),
(54, 11, 18, 4, '2019-03-10 04:46:27', '2019-03-10 04:46:27', NULL),
(55, 11, 9, 5, '2019-03-10 04:46:57', '2019-03-10 04:46:57', NULL),
(56, 12, 9, 1, '2019-03-10 04:47:28', '2019-03-10 04:47:28', NULL),
(57, 12, 10, 2, '2019-03-10 04:47:59', '2019-03-10 04:47:59', NULL),
(58, 12, 17, 3, '2019-03-10 04:48:30', '2019-03-10 04:48:30', NULL),
(59, 12, 19, 4, '2019-03-10 04:49:01', '2019-03-10 04:49:01', NULL),
(60, 12, 18, 5, '2019-03-10 05:18:40', '2019-03-10 05:18:40', NULL),
(61, 13, 9, 1, '2019-03-10 05:19:11', '2019-03-10 05:19:11', NULL),
(62, 13, 10, 2, '2019-03-10 05:19:42', '2019-03-10 05:19:42', NULL),
(63, 13, 17, 3, '2019-03-10 05:20:13', '2019-03-10 05:20:13', NULL),
(64, 13, 19, 4, '2019-03-10 05:20:43', '2019-03-10 05:20:43', NULL),
(65, 13, 18, 5, '2019-03-10 05:21:14', '2019-03-10 05:21:14', NULL),
(66, 14, 10, 1, '2019-03-10 05:21:45', '2019-03-10 05:21:45', NULL),
(67, 14, 18, 2, '2019-03-10 05:22:16', '2019-03-10 05:22:16', NULL),
(68, 14, 19, 3, '2019-03-10 05:22:47', '2019-03-10 05:22:47', NULL),
(69, 14, 17, 4, '2019-03-10 05:23:17', '2019-03-10 05:23:17', NULL),
(70, 14, 9, 5, '2019-03-10 05:23:48', '2019-03-10 05:23:48', NULL),
(71, 15, 9, 1, '2019-03-10 05:24:20', '2019-03-10 05:24:20', NULL),
(72, 15, 10, 2, '2019-03-10 05:24:50', '2019-03-10 05:24:50', NULL),
(73, 15, 18, 3, '2019-03-10 05:25:20', '2019-03-10 05:25:20', NULL),
(74, 15, 19, 4, '2019-03-10 05:25:51', '2019-03-10 05:25:51', NULL),
(75, 15, 17, 5, '2019-03-10 05:26:21', '2019-03-10 05:26:21', NULL),
(76, 16, 10, 1, '2019-03-10 05:26:52', '2019-03-10 05:26:52', NULL),
(77, 16, 18, 2, '2019-03-10 05:27:22', '2019-03-10 05:27:22', NULL),
(78, 16, 19, 3, '2019-03-10 06:46:03', '2019-03-10 06:46:03', NULL),
(79, 16, 17, 4, '2019-03-10 06:46:33', '2019-03-10 06:46:33', NULL),
(80, 16, 9, 5, '2019-03-10 06:47:01', '2019-03-10 06:47:01', NULL),
(81, 17, 20, 1, '2019-03-16 09:21:41', '2019-03-16 09:21:41', 1),
(82, 17, 17, 2, '2019-03-16 09:21:47', '2019-03-16 09:21:47', 1),
(83, 17, 19, 3, '2019-03-16 09:21:58', '2019-03-16 09:21:58', 1),
(84, 17, 18, 4, '2019-03-16 09:22:07', '2019-03-16 09:22:07', NULL),
(85, 17, 10, 5, '2019-03-16 09:22:11', '2019-03-16 09:22:11', NULL),
(86, 18, 20, 1, '2019-03-20 09:10:56', '2019-03-20 09:10:56', 1),
(87, 18, 17, 2, '2019-03-20 09:11:08', '2019-03-20 09:11:08', 1),
(88, 18, 19, 3, '2019-03-20 09:11:39', '2019-03-20 09:11:39', 1),
(89, 18, 18, 4, '2019-03-20 09:12:10', '2019-03-20 09:12:10', NULL),
(90, 18, 10, 5, '2019-03-20 09:12:41', '2019-03-20 09:12:41', NULL);

-- --------------------------------------------------------

--
-- Table structure for table `test_question_answers`
--

CREATE TABLE `test_question_answers` (
  `id` int(11) NOT NULL,
  `test_question_id` int(11) DEFAULT NULL,
  `answer_id` int(11) DEFAULT NULL,
  `number` int(11) DEFAULT NULL,
  `created_at` timestamp NULL DEFAULT NULL,
  `updated_at` timestamp NULL DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=latin1;

--
-- Dumping data for table `test_question_answers`
--

INSERT INTO `test_question_answers` (`id`, `test_question_id`, `answer_id`, `number`, `created_at`, `updated_at`) VALUES
(1, 1, 17, 1, '2019-03-09 06:50:45', '2019-03-09 06:50:45'),
(2, 1, 14, 2, '2019-03-09 06:50:45', '2019-03-09 06:50:45'),
(3, 1, 15, 3, '2019-03-09 06:50:45', '2019-03-09 06:50:45'),
(4, 1, 16, 4, '2019-03-09 06:50:45', '2019-03-09 06:50:45'),
(5, 1, 13, 5, '2019-03-09 06:50:45', '2019-03-09 06:50:45'),
(6, 2, 22, 1, '2019-03-09 06:51:19', '2019-03-09 06:51:19'),
(7, 2, 18, 2, '2019-03-09 06:51:19', '2019-03-09 06:51:19'),
(8, 2, 20, 3, '2019-03-09 06:51:19', '2019-03-09 06:51:19'),
(9, 2, 21, 4, '2019-03-09 06:51:19', '2019-03-09 06:51:19'),
(10, 2, 19, 5, '2019-03-09 06:51:19', '2019-03-09 06:51:19'),
(11, 3, 61, 1, '2019-03-09 06:51:32', '2019-03-09 06:51:32'),
(12, 3, 62, 2, '2019-03-09 06:51:32', '2019-03-09 06:51:32'),
(13, 3, 60, 3, '2019-03-09 06:51:32', '2019-03-09 06:51:32'),
(14, 3, 58, 4, '2019-03-09 06:51:32', '2019-03-09 06:51:32'),
(15, 3, 59, 5, '2019-03-09 06:51:32', '2019-03-09 06:51:32'),
(16, 4, 63, 1, '2019-03-09 06:51:45', '2019-03-09 06:51:45'),
(17, 4, 64, 2, '2019-03-09 06:51:45', '2019-03-09 06:51:45'),
(18, 4, 67, 3, '2019-03-09 06:51:45', '2019-03-09 06:51:45'),
(19, 4, 65, 4, '2019-03-09 06:51:45', '2019-03-09 06:51:45'),
(20, 4, 66, 5, '2019-03-09 06:51:45', '2019-03-09 06:51:45'),
(21, 5, 56, 1, '2019-03-09 06:51:51', '2019-03-09 06:51:51'),
(22, 5, 54, 2, '2019-03-09 06:51:51', '2019-03-09 06:51:51'),
(23, 5, 53, 3, '2019-03-09 06:51:51', '2019-03-09 06:51:51'),
(24, 5, 57, 4, '2019-03-09 06:51:51', '2019-03-09 06:51:51'),
(25, 5, 55, 5, '2019-03-09 06:51:51', '2019-03-09 06:51:51'),
(26, 6, 17, 1, '2019-03-10 04:20:20', '2019-03-10 04:20:20'),
(27, 6, 13, 2, '2019-03-10 04:20:20', '2019-03-10 04:20:20'),
(28, 6, 14, 3, '2019-03-10 04:20:20', '2019-03-10 04:20:20'),
(29, 6, 16, 4, '2019-03-10 04:20:20', '2019-03-10 04:20:20'),
(30, 6, 15, 5, '2019-03-10 04:20:20', '2019-03-10 04:20:20'),
(31, 7, 19, 1, '2019-03-10 04:20:51', '2019-03-10 04:20:51'),
(32, 7, 22, 2, '2019-03-10 04:20:51', '2019-03-10 04:20:51'),
(33, 7, 18, 3, '2019-03-10 04:20:51', '2019-03-10 04:20:51'),
(34, 7, 21, 4, '2019-03-10 04:20:51', '2019-03-10 04:20:51'),
(35, 7, 20, 5, '2019-03-10 04:20:51', '2019-03-10 04:20:51'),
(36, 8, 53, 1, '2019-03-10 04:21:20', '2019-03-10 04:21:20'),
(37, 8, 56, 2, '2019-03-10 04:21:20', '2019-03-10 04:21:20'),
(38, 8, 57, 3, '2019-03-10 04:21:20', '2019-03-10 04:21:20'),
(39, 8, 54, 4, '2019-03-10 04:21:20', '2019-03-10 04:21:20'),
(40, 8, 55, 5, '2019-03-10 04:21:20', '2019-03-10 04:21:20'),
(41, 9, 65, 1, '2019-03-10 04:21:50', '2019-03-10 04:21:50'),
(42, 9, 67, 2, '2019-03-10 04:21:50', '2019-03-10 04:21:50'),
(43, 9, 66, 3, '2019-03-10 04:21:50', '2019-03-10 04:21:50'),
(44, 9, 63, 4, '2019-03-10 04:21:50', '2019-03-10 04:21:50'),
(45, 9, 64, 5, '2019-03-10 04:21:50', '2019-03-10 04:21:50'),
(46, 10, 59, 1, '2019-03-10 04:22:21', '2019-03-10 04:22:21'),
(47, 10, 62, 2, '2019-03-10 04:22:21', '2019-03-10 04:22:21'),
(48, 10, 61, 3, '2019-03-10 04:22:21', '2019-03-10 04:22:21'),
(49, 10, 60, 4, '2019-03-10 04:22:21', '2019-03-10 04:22:21'),
(50, 10, 58, 5, '2019-03-10 04:22:21', '2019-03-10 04:22:21'),
(51, 11, 19, 1, '2019-03-10 04:22:52', '2019-03-10 04:22:52'),
(52, 11, 21, 2, '2019-03-10 04:22:52', '2019-03-10 04:22:52'),
(53, 11, 22, 3, '2019-03-10 04:22:52', '2019-03-10 04:22:52'),
(54, 11, 20, 4, '2019-03-10 04:22:52', '2019-03-10 04:22:52'),
(55, 11, 18, 5, '2019-03-10 04:22:52', '2019-03-10 04:22:52'),
(56, 12, 54, 1, '2019-03-10 04:23:23', '2019-03-10 04:23:23'),
(57, 12, 53, 2, '2019-03-10 04:23:23', '2019-03-10 04:23:23'),
(58, 12, 57, 3, '2019-03-10 04:23:23', '2019-03-10 04:23:23'),
(59, 12, 55, 4, '2019-03-10 04:23:23', '2019-03-10 04:23:23'),
(60, 12, 56, 5, '2019-03-10 04:23:23', '2019-03-10 04:23:23'),
(61, 13, 63, 1, '2019-03-10 04:23:53', '2019-03-10 04:23:53'),
(62, 13, 65, 2, '2019-03-10 04:23:53', '2019-03-10 04:23:53'),
(63, 13, 66, 3, '2019-03-10 04:23:53', '2019-03-10 04:23:53'),
(64, 13, 64, 4, '2019-03-10 04:23:53', '2019-03-10 04:23:53'),
(65, 13, 67, 5, '2019-03-10 04:23:53', '2019-03-10 04:23:53'),
(66, 14, 62, 1, '2019-03-10 04:24:23', '2019-03-10 04:24:23'),
(67, 14, 59, 2, '2019-03-10 04:24:23', '2019-03-10 04:24:23'),
(68, 14, 58, 3, '2019-03-10 04:24:23', '2019-03-10 04:24:23'),
(69, 14, 60, 4, '2019-03-10 04:24:23', '2019-03-10 04:24:23'),
(70, 14, 61, 5, '2019-03-10 04:24:23', '2019-03-10 04:24:23'),
(71, 15, 15, 1, '2019-03-10 04:24:53', '2019-03-10 04:24:53'),
(72, 15, 16, 2, '2019-03-10 04:24:53', '2019-03-10 04:24:53'),
(73, 15, 13, 3, '2019-03-10 04:24:53', '2019-03-10 04:24:53'),
(74, 15, 14, 4, '2019-03-10 04:24:53', '2019-03-10 04:24:53'),
(75, 15, 17, 5, '2019-03-10 04:24:53', '2019-03-10 04:24:53'),
(76, 16, 18, 1, '2019-03-10 04:25:24', '2019-03-10 04:25:24'),
(77, 16, 20, 2, '2019-03-10 04:25:24', '2019-03-10 04:25:24'),
(78, 16, 22, 3, '2019-03-10 04:25:24', '2019-03-10 04:25:24'),
(79, 16, 19, 4, '2019-03-10 04:25:24', '2019-03-10 04:25:24'),
(80, 16, 21, 5, '2019-03-10 04:25:24', '2019-03-10 04:25:24'),
(81, 17, 60, 1, '2019-03-10 04:25:54', '2019-03-10 04:25:54'),
(82, 17, 61, 2, '2019-03-10 04:25:54', '2019-03-10 04:25:54'),
(83, 17, 59, 3, '2019-03-10 04:25:54', '2019-03-10 04:25:54'),
(84, 17, 58, 4, '2019-03-10 04:25:54', '2019-03-10 04:25:54'),
(85, 17, 62, 5, '2019-03-10 04:25:54', '2019-03-10 04:25:54'),
(86, 18, 65, 1, '2019-03-10 04:27:00', '2019-03-10 04:27:00'),
(87, 18, 64, 2, '2019-03-10 04:27:01', '2019-03-10 04:27:01'),
(88, 18, 66, 3, '2019-03-10 04:27:01', '2019-03-10 04:27:01'),
(89, 18, 67, 4, '2019-03-10 04:27:01', '2019-03-10 04:27:01'),
(90, 18, 63, 5, '2019-03-10 04:27:01', '2019-03-10 04:27:01'),
(91, 19, 57, 1, '2019-03-10 04:27:31', '2019-03-10 04:27:31'),
(92, 19, 54, 2, '2019-03-10 04:27:31', '2019-03-10 04:27:31'),
(93, 19, 53, 3, '2019-03-10 04:27:31', '2019-03-10 04:27:31'),
(94, 19, 56, 4, '2019-03-10 04:27:31', '2019-03-10 04:27:31'),
(95, 19, 55, 5, '2019-03-10 04:27:31', '2019-03-10 04:27:31'),
(96, 20, 16, 1, '2019-03-10 04:28:02', '2019-03-10 04:28:02'),
(97, 20, 15, 2, '2019-03-10 04:28:02', '2019-03-10 04:28:02'),
(98, 20, 17, 3, '2019-03-10 04:28:02', '2019-03-10 04:28:02'),
(99, 20, 14, 4, '2019-03-10 04:28:02', '2019-03-10 04:28:02'),
(100, 20, 13, 5, '2019-03-10 04:28:02', '2019-03-10 04:28:02'),
(101, 21, 22, 1, '2019-03-10 04:28:35', '2019-03-10 04:28:35'),
(102, 21, 21, 2, '2019-03-10 04:28:35', '2019-03-10 04:28:35'),
(103, 21, 20, 3, '2019-03-10 04:28:35', '2019-03-10 04:28:35'),
(104, 21, 19, 4, '2019-03-10 04:28:35', '2019-03-10 04:28:35'),
(105, 21, 18, 5, '2019-03-10 04:28:35', '2019-03-10 04:28:35'),
(106, 22, 55, 1, '2019-03-10 04:29:06', '2019-03-10 04:29:06'),
(107, 22, 53, 2, '2019-03-10 04:29:06', '2019-03-10 04:29:06'),
(108, 22, 56, 3, '2019-03-10 04:29:06', '2019-03-10 04:29:06'),
(109, 22, 54, 4, '2019-03-10 04:29:06', '2019-03-10 04:29:06'),
(110, 22, 57, 5, '2019-03-10 04:29:06', '2019-03-10 04:29:06'),
(111, 23, 63, 1, '2019-03-10 04:29:36', '2019-03-10 04:29:36'),
(112, 23, 65, 2, '2019-03-10 04:29:36', '2019-03-10 04:29:36'),
(113, 23, 64, 3, '2019-03-10 04:29:36', '2019-03-10 04:29:36'),
(114, 23, 66, 4, '2019-03-10 04:29:36', '2019-03-10 04:29:36'),
(115, 23, 67, 5, '2019-03-10 04:29:36', '2019-03-10 04:29:36'),
(116, 24, 60, 1, '2019-03-10 04:30:07', '2019-03-10 04:30:07'),
(117, 24, 61, 2, '2019-03-10 04:30:07', '2019-03-10 04:30:07'),
(118, 24, 62, 3, '2019-03-10 04:30:07', '2019-03-10 04:30:07'),
(119, 24, 58, 4, '2019-03-10 04:30:07', '2019-03-10 04:30:07'),
(120, 24, 59, 5, '2019-03-10 04:30:07', '2019-03-10 04:30:07'),
(121, 25, 17, 1, '2019-03-10 04:30:38', '2019-03-10 04:30:38'),
(122, 25, 15, 2, '2019-03-10 04:30:38', '2019-03-10 04:30:38'),
(123, 25, 13, 3, '2019-03-10 04:30:38', '2019-03-10 04:30:38'),
(124, 25, 14, 4, '2019-03-10 04:30:38', '2019-03-10 04:30:38'),
(125, 25, 16, 5, '2019-03-10 04:30:38', '2019-03-10 04:30:38'),
(126, 26, 18, 1, '2019-03-10 04:31:34', '2019-03-10 04:31:34'),
(127, 26, 21, 2, '2019-03-10 04:31:35', '2019-03-10 04:31:35'),
(128, 26, 20, 3, '2019-03-10 04:31:35', '2019-03-10 04:31:35'),
(129, 26, 22, 4, '2019-03-10 04:31:35', '2019-03-10 04:31:35'),
(130, 26, 19, 5, '2019-03-10 04:31:35', '2019-03-10 04:31:35'),
(131, 27, 61, 1, '2019-03-10 04:32:04', '2019-03-10 04:32:04'),
(132, 27, 59, 2, '2019-03-10 04:32:05', '2019-03-10 04:32:05'),
(133, 27, 58, 3, '2019-03-10 04:32:05', '2019-03-10 04:32:05'),
(134, 27, 60, 4, '2019-03-10 04:32:05', '2019-03-10 04:32:05'),
(135, 27, 62, 5, '2019-03-10 04:32:05', '2019-03-10 04:32:05'),
(136, 28, 66, 1, '2019-03-10 04:32:55', '2019-03-10 04:32:55'),
(137, 28, 67, 2, '2019-03-10 04:32:55', '2019-03-10 04:32:55'),
(138, 28, 65, 3, '2019-03-10 04:32:55', '2019-03-10 04:32:55'),
(139, 28, 63, 4, '2019-03-10 04:32:55', '2019-03-10 04:32:55'),
(140, 28, 64, 5, '2019-03-10 04:32:55', '2019-03-10 04:32:55'),
(141, 29, 55, 1, '2019-03-10 04:33:40', '2019-03-10 04:33:40'),
(142, 29, 56, 2, '2019-03-10 04:33:40', '2019-03-10 04:33:40'),
(143, 29, 54, 3, '2019-03-10 04:33:40', '2019-03-10 04:33:40'),
(144, 29, 53, 4, '2019-03-10 04:33:40', '2019-03-10 04:33:40'),
(145, 29, 57, 5, '2019-03-10 04:33:40', '2019-03-10 04:33:40'),
(146, 30, 15, 1, '2019-03-10 04:34:15', '2019-03-10 04:34:15'),
(147, 30, 14, 2, '2019-03-10 04:34:15', '2019-03-10 04:34:15'),
(148, 30, 17, 3, '2019-03-10 04:34:15', '2019-03-10 04:34:15'),
(149, 30, 16, 4, '2019-03-10 04:34:15', '2019-03-10 04:34:15'),
(150, 30, 13, 5, '2019-03-10 04:34:15', '2019-03-10 04:34:15'),
(151, 31, 16, 1, '2019-03-10 04:34:47', '2019-03-10 04:34:47'),
(152, 31, 14, 2, '2019-03-10 04:34:47', '2019-03-10 04:34:47'),
(153, 31, 13, 3, '2019-03-10 04:34:47', '2019-03-10 04:34:47'),
(154, 31, 15, 4, '2019-03-10 04:34:47', '2019-03-10 04:34:47'),
(155, 31, 17, 5, '2019-03-10 04:34:47', '2019-03-10 04:34:47'),
(156, 32, 21, 1, '2019-03-10 04:35:17', '2019-03-10 04:35:17'),
(157, 32, 18, 2, '2019-03-10 04:35:17', '2019-03-10 04:35:17'),
(158, 32, 19, 3, '2019-03-10 04:35:17', '2019-03-10 04:35:17'),
(159, 32, 20, 4, '2019-03-10 04:35:17', '2019-03-10 04:35:17'),
(160, 32, 22, 5, '2019-03-10 04:35:17', '2019-03-10 04:35:17'),
(161, 33, 61, 1, '2019-03-10 04:35:46', '2019-03-10 04:35:46'),
(162, 33, 58, 2, '2019-03-10 04:35:46', '2019-03-10 04:35:46'),
(163, 33, 62, 3, '2019-03-10 04:35:46', '2019-03-10 04:35:46'),
(164, 33, 60, 4, '2019-03-10 04:35:46', '2019-03-10 04:35:46'),
(165, 33, 59, 5, '2019-03-10 04:35:47', '2019-03-10 04:35:47'),
(166, 34, 67, 1, '2019-03-10 04:36:16', '2019-03-10 04:36:16'),
(167, 34, 63, 2, '2019-03-10 04:36:16', '2019-03-10 04:36:16'),
(168, 34, 65, 3, '2019-03-10 04:36:17', '2019-03-10 04:36:17'),
(169, 34, 66, 4, '2019-03-10 04:36:17', '2019-03-10 04:36:17'),
(170, 34, 64, 5, '2019-03-10 04:36:17', '2019-03-10 04:36:17'),
(171, 35, 57, 1, '2019-03-10 04:36:47', '2019-03-10 04:36:47'),
(172, 35, 53, 2, '2019-03-10 04:36:47', '2019-03-10 04:36:47'),
(173, 35, 54, 3, '2019-03-10 04:36:47', '2019-03-10 04:36:47'),
(174, 35, 56, 4, '2019-03-10 04:36:47', '2019-03-10 04:36:47'),
(175, 35, 55, 5, '2019-03-10 04:36:47', '2019-03-10 04:36:47'),
(176, 36, 21, 1, '2019-03-10 04:37:18', '2019-03-10 04:37:18'),
(177, 36, 20, 2, '2019-03-10 04:37:18', '2019-03-10 04:37:18'),
(178, 36, 18, 3, '2019-03-10 04:37:18', '2019-03-10 04:37:18'),
(179, 36, 19, 4, '2019-03-10 04:37:18', '2019-03-10 04:37:18'),
(180, 36, 22, 5, '2019-03-10 04:37:18', '2019-03-10 04:37:18'),
(181, 37, 61, 1, '2019-03-10 04:37:48', '2019-03-10 04:37:48'),
(182, 37, 62, 2, '2019-03-10 04:37:48', '2019-03-10 04:37:48'),
(183, 37, 59, 3, '2019-03-10 04:37:48', '2019-03-10 04:37:48'),
(184, 37, 58, 4, '2019-03-10 04:37:48', '2019-03-10 04:37:48'),
(185, 37, 60, 5, '2019-03-10 04:37:48', '2019-03-10 04:37:48'),
(186, 38, 64, 1, '2019-03-10 04:38:18', '2019-03-10 04:38:18'),
(187, 38, 66, 2, '2019-03-10 04:38:18', '2019-03-10 04:38:18'),
(188, 38, 67, 3, '2019-03-10 04:38:18', '2019-03-10 04:38:18'),
(189, 38, 65, 4, '2019-03-10 04:38:18', '2019-03-10 04:38:18'),
(190, 38, 63, 5, '2019-03-10 04:38:18', '2019-03-10 04:38:18'),
(191, 39, 53, 1, '2019-03-10 04:38:48', '2019-03-10 04:38:48'),
(192, 39, 54, 2, '2019-03-10 04:38:48', '2019-03-10 04:38:48'),
(193, 39, 56, 3, '2019-03-10 04:38:48', '2019-03-10 04:38:48'),
(194, 39, 57, 4, '2019-03-10 04:38:48', '2019-03-10 04:38:48'),
(195, 39, 55, 5, '2019-03-10 04:38:48', '2019-03-10 04:38:48'),
(196, 40, 17, 1, '2019-03-10 04:39:19', '2019-03-10 04:39:19'),
(197, 40, 15, 2, '2019-03-10 04:39:19', '2019-03-10 04:39:19'),
(198, 40, 16, 3, '2019-03-10 04:39:19', '2019-03-10 04:39:19'),
(199, 40, 13, 4, '2019-03-10 04:39:19', '2019-03-10 04:39:19'),
(200, 40, 14, 5, '2019-03-10 04:39:19', '2019-03-10 04:39:19'),
(201, 41, 15, 1, '2019-03-10 04:39:50', '2019-03-10 04:39:50'),
(202, 41, 17, 2, '2019-03-10 04:39:50', '2019-03-10 04:39:50'),
(203, 41, 16, 3, '2019-03-10 04:39:50', '2019-03-10 04:39:50'),
(204, 41, 13, 4, '2019-03-10 04:39:50', '2019-03-10 04:39:50'),
(205, 41, 14, 5, '2019-03-10 04:39:50', '2019-03-10 04:39:50'),
(206, 42, 18, 1, '2019-03-10 04:40:20', '2019-03-10 04:40:20'),
(207, 42, 21, 2, '2019-03-10 04:40:20', '2019-03-10 04:40:20'),
(208, 42, 20, 3, '2019-03-10 04:40:20', '2019-03-10 04:40:20'),
(209, 42, 19, 4, '2019-03-10 04:40:20', '2019-03-10 04:40:20'),
(210, 42, 22, 5, '2019-03-10 04:40:20', '2019-03-10 04:40:20'),
(211, 43, 62, 1, '2019-03-10 04:40:50', '2019-03-10 04:40:50'),
(212, 43, 61, 2, '2019-03-10 04:40:50', '2019-03-10 04:40:50'),
(213, 43, 59, 3, '2019-03-10 04:40:50', '2019-03-10 04:40:50'),
(214, 43, 60, 4, '2019-03-10 04:40:50', '2019-03-10 04:40:50'),
(215, 43, 58, 5, '2019-03-10 04:40:50', '2019-03-10 04:40:50'),
(216, 44, 64, 1, '2019-03-10 04:41:20', '2019-03-10 04:41:20'),
(217, 44, 63, 2, '2019-03-10 04:41:20', '2019-03-10 04:41:20'),
(218, 44, 67, 3, '2019-03-10 04:41:20', '2019-03-10 04:41:20'),
(219, 44, 66, 4, '2019-03-10 04:41:20', '2019-03-10 04:41:20'),
(220, 44, 65, 5, '2019-03-10 04:41:21', '2019-03-10 04:41:21'),
(221, 45, 54, 1, '2019-03-10 04:41:50', '2019-03-10 04:41:50'),
(222, 45, 57, 2, '2019-03-10 04:41:50', '2019-03-10 04:41:50'),
(223, 45, 53, 3, '2019-03-10 04:41:50', '2019-03-10 04:41:50'),
(224, 45, 56, 4, '2019-03-10 04:41:51', '2019-03-10 04:41:51'),
(225, 45, 55, 5, '2019-03-10 04:41:51', '2019-03-10 04:41:51'),
(226, 46, 21, 1, '2019-03-10 04:42:24', '2019-03-10 04:42:24'),
(227, 46, 18, 2, '2019-03-10 04:42:24', '2019-03-10 04:42:24'),
(228, 46, 22, 3, '2019-03-10 04:42:24', '2019-03-10 04:42:24'),
(229, 46, 20, 4, '2019-03-10 04:42:25', '2019-03-10 04:42:25'),
(230, 46, 19, 5, '2019-03-10 04:42:25', '2019-03-10 04:42:25'),
(231, 47, 59, 1, '2019-03-10 04:42:54', '2019-03-10 04:42:54'),
(232, 47, 61, 2, '2019-03-10 04:42:54', '2019-03-10 04:42:54'),
(233, 47, 60, 3, '2019-03-10 04:42:54', '2019-03-10 04:42:54'),
(234, 47, 58, 4, '2019-03-10 04:42:55', '2019-03-10 04:42:55'),
(235, 47, 62, 5, '2019-03-10 04:42:55', '2019-03-10 04:42:55'),
(236, 48, 65, 1, '2019-03-10 04:43:25', '2019-03-10 04:43:25'),
(237, 48, 66, 2, '2019-03-10 04:43:25', '2019-03-10 04:43:25'),
(238, 48, 64, 3, '2019-03-10 04:43:25', '2019-03-10 04:43:25'),
(239, 48, 63, 4, '2019-03-10 04:43:25', '2019-03-10 04:43:25'),
(240, 48, 67, 5, '2019-03-10 04:43:25', '2019-03-10 04:43:25'),
(241, 49, 53, 1, '2019-03-10 04:43:55', '2019-03-10 04:43:55'),
(242, 49, 55, 2, '2019-03-10 04:43:55', '2019-03-10 04:43:55'),
(243, 49, 57, 3, '2019-03-10 04:43:56', '2019-03-10 04:43:56'),
(244, 49, 54, 4, '2019-03-10 04:43:56', '2019-03-10 04:43:56'),
(245, 49, 56, 5, '2019-03-10 04:43:56', '2019-03-10 04:43:56'),
(246, 50, 16, 1, '2019-03-10 04:44:25', '2019-03-10 04:44:25'),
(247, 50, 17, 2, '2019-03-10 04:44:25', '2019-03-10 04:44:25'),
(248, 50, 14, 3, '2019-03-10 04:44:25', '2019-03-10 04:44:25'),
(249, 50, 13, 4, '2019-03-10 04:44:25', '2019-03-10 04:44:25'),
(250, 50, 15, 5, '2019-03-10 04:44:25', '2019-03-10 04:44:25'),
(251, 51, 21, 1, '2019-03-10 04:44:56', '2019-03-10 04:44:56'),
(252, 51, 19, 2, '2019-03-10 04:44:56', '2019-03-10 04:44:56'),
(253, 51, 18, 3, '2019-03-10 04:44:56', '2019-03-10 04:44:56'),
(254, 51, 20, 4, '2019-03-10 04:44:56', '2019-03-10 04:44:56'),
(255, 51, 22, 5, '2019-03-10 04:44:56', '2019-03-10 04:44:56'),
(256, 52, 57, 1, '2019-03-10 04:45:27', '2019-03-10 04:45:27'),
(257, 52, 55, 2, '2019-03-10 04:45:27', '2019-03-10 04:45:27'),
(258, 52, 54, 3, '2019-03-10 04:45:27', '2019-03-10 04:45:27'),
(259, 52, 53, 4, '2019-03-10 04:45:27', '2019-03-10 04:45:27'),
(260, 52, 56, 5, '2019-03-10 04:45:27', '2019-03-10 04:45:27'),
(261, 53, 65, 1, '2019-03-10 04:45:57', '2019-03-10 04:45:57'),
(262, 53, 63, 2, '2019-03-10 04:45:57', '2019-03-10 04:45:57'),
(263, 53, 64, 3, '2019-03-10 04:45:57', '2019-03-10 04:45:57'),
(264, 53, 67, 4, '2019-03-10 04:45:57', '2019-03-10 04:45:57'),
(265, 53, 66, 5, '2019-03-10 04:45:57', '2019-03-10 04:45:57'),
(266, 54, 62, 1, '2019-03-10 04:46:27', '2019-03-10 04:46:27'),
(267, 54, 59, 2, '2019-03-10 04:46:27', '2019-03-10 04:46:27'),
(268, 54, 61, 3, '2019-03-10 04:46:27', '2019-03-10 04:46:27'),
(269, 54, 60, 4, '2019-03-10 04:46:27', '2019-03-10 04:46:27'),
(270, 54, 58, 5, '2019-03-10 04:46:27', '2019-03-10 04:46:27'),
(271, 55, 13, 1, '2019-03-10 04:46:57', '2019-03-10 04:46:57'),
(272, 55, 14, 2, '2019-03-10 04:46:57', '2019-03-10 04:46:57'),
(273, 55, 16, 3, '2019-03-10 04:46:57', '2019-03-10 04:46:57'),
(274, 55, 17, 4, '2019-03-10 04:46:57', '2019-03-10 04:46:57'),
(275, 55, 15, 5, '2019-03-10 04:46:57', '2019-03-10 04:46:57'),
(276, 56, 15, 1, '2019-03-10 04:47:28', '2019-03-10 04:47:28'),
(277, 56, 14, 2, '2019-03-10 04:47:28', '2019-03-10 04:47:28'),
(278, 56, 13, 3, '2019-03-10 04:47:28', '2019-03-10 04:47:28'),
(279, 56, 16, 4, '2019-03-10 04:47:28', '2019-03-10 04:47:28'),
(280, 56, 17, 5, '2019-03-10 04:47:28', '2019-03-10 04:47:28'),
(281, 57, 18, 1, '2019-03-10 04:47:59', '2019-03-10 04:47:59'),
(282, 57, 22, 2, '2019-03-10 04:47:59', '2019-03-10 04:47:59'),
(283, 57, 19, 3, '2019-03-10 04:47:59', '2019-03-10 04:47:59'),
(284, 57, 21, 4, '2019-03-10 04:47:59', '2019-03-10 04:47:59'),
(285, 57, 20, 5, '2019-03-10 04:47:59', '2019-03-10 04:47:59'),
(286, 58, 55, 1, '2019-03-10 04:48:30', '2019-03-10 04:48:30'),
(287, 58, 56, 2, '2019-03-10 04:48:30', '2019-03-10 04:48:30'),
(288, 58, 57, 3, '2019-03-10 04:48:30', '2019-03-10 04:48:30'),
(289, 58, 54, 4, '2019-03-10 04:48:30', '2019-03-10 04:48:30'),
(290, 58, 53, 5, '2019-03-10 04:48:30', '2019-03-10 04:48:30'),
(291, 59, 67, 1, '2019-03-10 04:49:01', '2019-03-10 04:49:01'),
(292, 59, 64, 2, '2019-03-10 04:49:01', '2019-03-10 04:49:01'),
(293, 59, 66, 3, '2019-03-10 04:49:01', '2019-03-10 04:49:01'),
(294, 59, 65, 4, '2019-03-10 04:49:01', '2019-03-10 04:49:01'),
(295, 59, 63, 5, '2019-03-10 04:49:01', '2019-03-10 04:49:01'),
(296, 60, 60, 1, '2019-03-10 05:18:40', '2019-03-10 05:18:40'),
(297, 60, 62, 2, '2019-03-10 05:18:40', '2019-03-10 05:18:40'),
(298, 60, 59, 3, '2019-03-10 05:18:41', '2019-03-10 05:18:41'),
(299, 60, 61, 4, '2019-03-10 05:18:41', '2019-03-10 05:18:41'),
(300, 60, 58, 5, '2019-03-10 05:18:41', '2019-03-10 05:18:41'),
(301, 61, 14, 1, '2019-03-10 05:19:11', '2019-03-10 05:19:11'),
(302, 61, 13, 2, '2019-03-10 05:19:11', '2019-03-10 05:19:11'),
(303, 61, 16, 3, '2019-03-10 05:19:11', '2019-03-10 05:19:11'),
(304, 61, 15, 4, '2019-03-10 05:19:11', '2019-03-10 05:19:11'),
(305, 61, 17, 5, '2019-03-10 05:19:11', '2019-03-10 05:19:11'),
(306, 62, 18, 1, '2019-03-10 05:19:42', '2019-03-10 05:19:42'),
(307, 62, 21, 2, '2019-03-10 05:19:42', '2019-03-10 05:19:42'),
(308, 62, 22, 3, '2019-03-10 05:19:42', '2019-03-10 05:19:42'),
(309, 62, 20, 4, '2019-03-10 05:19:42', '2019-03-10 05:19:42'),
(310, 62, 19, 5, '2019-03-10 05:19:42', '2019-03-10 05:19:42'),
(311, 63, 57, 1, '2019-03-10 05:20:13', '2019-03-10 05:20:13'),
(312, 63, 56, 2, '2019-03-10 05:20:13', '2019-03-10 05:20:13'),
(313, 63, 55, 3, '2019-03-10 05:20:13', '2019-03-10 05:20:13'),
(314, 63, 53, 4, '2019-03-10 05:20:13', '2019-03-10 05:20:13'),
(315, 63, 54, 5, '2019-03-10 05:20:13', '2019-03-10 05:20:13'),
(316, 64, 67, 1, '2019-03-10 05:20:44', '2019-03-10 05:20:44'),
(317, 64, 64, 2, '2019-03-10 05:20:44', '2019-03-10 05:20:44'),
(318, 64, 63, 3, '2019-03-10 05:20:44', '2019-03-10 05:20:44'),
(319, 64, 65, 4, '2019-03-10 05:20:44', '2019-03-10 05:20:44'),
(320, 64, 66, 5, '2019-03-10 05:20:44', '2019-03-10 05:20:44'),
(321, 65, 61, 1, '2019-03-10 05:21:14', '2019-03-10 05:21:14'),
(322, 65, 60, 2, '2019-03-10 05:21:14', '2019-03-10 05:21:14'),
(323, 65, 62, 3, '2019-03-10 05:21:14', '2019-03-10 05:21:14'),
(324, 65, 59, 4, '2019-03-10 05:21:14', '2019-03-10 05:21:14'),
(325, 65, 58, 5, '2019-03-10 05:21:14', '2019-03-10 05:21:14'),
(326, 66, 20, 1, '2019-03-10 05:21:45', '2019-03-10 05:21:45'),
(327, 66, 18, 2, '2019-03-10 05:21:45', '2019-03-10 05:21:45'),
(328, 66, 21, 3, '2019-03-10 05:21:45', '2019-03-10 05:21:45'),
(329, 66, 19, 4, '2019-03-10 05:21:45', '2019-03-10 05:21:45'),
(330, 66, 22, 5, '2019-03-10 05:21:45', '2019-03-10 05:21:45'),
(331, 67, 58, 1, '2019-03-10 05:22:16', '2019-03-10 05:22:16'),
(332, 67, 59, 2, '2019-03-10 05:22:16', '2019-03-10 05:22:16'),
(333, 67, 61, 3, '2019-03-10 05:22:16', '2019-03-10 05:22:16'),
(334, 67, 60, 4, '2019-03-10 05:22:16', '2019-03-10 05:22:16'),
(335, 67, 62, 5, '2019-03-10 05:22:16', '2019-03-10 05:22:16'),
(336, 68, 67, 1, '2019-03-10 05:22:47', '2019-03-10 05:22:47'),
(337, 68, 63, 2, '2019-03-10 05:22:47', '2019-03-10 05:22:47'),
(338, 68, 64, 3, '2019-03-10 05:22:47', '2019-03-10 05:22:47'),
(339, 68, 66, 4, '2019-03-10 05:22:47', '2019-03-10 05:22:47'),
(340, 68, 65, 5, '2019-03-10 05:22:47', '2019-03-10 05:22:47'),
(341, 69, 55, 1, '2019-03-10 05:23:18', '2019-03-10 05:23:18'),
(342, 69, 54, 2, '2019-03-10 05:23:18', '2019-03-10 05:23:18'),
(343, 69, 57, 3, '2019-03-10 05:23:18', '2019-03-10 05:23:18'),
(344, 69, 56, 4, '2019-03-10 05:23:18', '2019-03-10 05:23:18'),
(345, 69, 53, 5, '2019-03-10 05:23:18', '2019-03-10 05:23:18'),
(346, 70, 16, 1, '2019-03-10 05:23:48', '2019-03-10 05:23:48'),
(347, 70, 15, 2, '2019-03-10 05:23:48', '2019-03-10 05:23:48'),
(348, 70, 13, 3, '2019-03-10 05:23:48', '2019-03-10 05:23:48'),
(349, 70, 17, 4, '2019-03-10 05:23:48', '2019-03-10 05:23:48'),
(350, 70, 14, 5, '2019-03-10 05:23:48', '2019-03-10 05:23:48'),
(351, 71, 16, 1, '2019-03-10 05:24:20', '2019-03-10 05:24:20'),
(352, 71, 15, 2, '2019-03-10 05:24:21', '2019-03-10 05:24:21'),
(353, 71, 14, 3, '2019-03-10 05:24:21', '2019-03-10 05:24:21'),
(354, 71, 13, 4, '2019-03-10 05:24:21', '2019-03-10 05:24:21'),
(355, 71, 17, 5, '2019-03-10 05:24:21', '2019-03-10 05:24:21'),
(356, 72, 22, 1, '2019-03-10 05:24:50', '2019-03-10 05:24:50'),
(357, 72, 18, 2, '2019-03-10 05:24:50', '2019-03-10 05:24:50'),
(358, 72, 21, 3, '2019-03-10 05:24:50', '2019-03-10 05:24:50'),
(359, 72, 20, 4, '2019-03-10 05:24:50', '2019-03-10 05:24:50'),
(360, 72, 19, 5, '2019-03-10 05:24:50', '2019-03-10 05:24:50'),
(361, 73, 59, 1, '2019-03-10 05:25:20', '2019-03-10 05:25:20'),
(362, 73, 58, 2, '2019-03-10 05:25:20', '2019-03-10 05:25:20'),
(363, 73, 60, 3, '2019-03-10 05:25:20', '2019-03-10 05:25:20'),
(364, 73, 61, 4, '2019-03-10 05:25:20', '2019-03-10 05:25:20'),
(365, 73, 62, 5, '2019-03-10 05:25:20', '2019-03-10 05:25:20'),
(366, 74, 63, 1, '2019-03-10 05:25:51', '2019-03-10 05:25:51'),
(367, 74, 65, 2, '2019-03-10 05:25:51', '2019-03-10 05:25:51'),
(368, 74, 67, 3, '2019-03-10 05:25:51', '2019-03-10 05:25:51'),
(369, 74, 66, 4, '2019-03-10 05:25:51', '2019-03-10 05:25:51'),
(370, 74, 64, 5, '2019-03-10 05:25:51', '2019-03-10 05:25:51'),
(371, 75, 54, 1, '2019-03-10 05:26:21', '2019-03-10 05:26:21'),
(372, 75, 56, 2, '2019-03-10 05:26:21', '2019-03-10 05:26:21'),
(373, 75, 57, 3, '2019-03-10 05:26:22', '2019-03-10 05:26:22'),
(374, 75, 55, 4, '2019-03-10 05:26:22', '2019-03-10 05:26:22'),
(375, 75, 53, 5, '2019-03-10 05:26:22', '2019-03-10 05:26:22'),
(376, 76, 18, 1, '2019-03-10 05:26:52', '2019-03-10 05:26:52'),
(377, 76, 21, 2, '2019-03-10 05:26:52', '2019-03-10 05:26:52'),
(378, 76, 22, 3, '2019-03-10 05:26:52', '2019-03-10 05:26:52'),
(379, 76, 20, 4, '2019-03-10 05:26:52', '2019-03-10 05:26:52'),
(380, 76, 19, 5, '2019-03-10 05:26:52', '2019-03-10 05:26:52'),
(381, 77, 61, 1, '2019-03-10 05:27:22', '2019-03-10 05:27:22'),
(382, 77, 58, 2, '2019-03-10 05:27:22', '2019-03-10 05:27:22'),
(383, 77, 62, 3, '2019-03-10 05:27:22', '2019-03-10 05:27:22'),
(384, 77, 60, 4, '2019-03-10 05:27:23', '2019-03-10 05:27:23'),
(385, 77, 59, 5, '2019-03-10 05:27:23', '2019-03-10 05:27:23'),
(386, 78, 65, 1, '2019-03-10 06:46:04', '2019-03-10 06:46:04'),
(387, 78, 67, 2, '2019-03-10 06:46:04', '2019-03-10 06:46:04'),
(388, 78, 63, 3, '2019-03-10 06:46:04', '2019-03-10 06:46:04'),
(389, 78, 66, 4, '2019-03-10 06:46:04', '2019-03-10 06:46:04'),
(390, 78, 64, 5, '2019-03-10 06:46:04', '2019-03-10 06:46:04'),
(391, 79, 56, 1, '2019-03-10 06:46:33', '2019-03-10 06:46:33'),
(392, 79, 53, 2, '2019-03-10 06:46:34', '2019-03-10 06:46:34'),
(393, 79, 57, 3, '2019-03-10 06:46:34', '2019-03-10 06:46:34'),
(394, 79, 55, 4, '2019-03-10 06:46:34', '2019-03-10 06:46:34'),
(395, 79, 54, 5, '2019-03-10 06:46:34', '2019-03-10 06:46:34'),
(396, 80, 13, 1, '2019-03-10 06:47:01', '2019-03-10 06:47:01'),
(397, 80, 16, 2, '2019-03-10 06:47:01', '2019-03-10 06:47:01'),
(398, 80, 15, 3, '2019-03-10 06:47:01', '2019-03-10 06:47:01'),
(399, 80, 14, 4, '2019-03-10 06:47:01', '2019-03-10 06:47:01'),
(400, 80, 17, 5, '2019-03-10 06:47:01', '2019-03-10 06:47:01'),
(401, 81, 68, 1, '2019-03-16 09:21:41', '2019-03-16 09:21:41'),
(402, 81, 72, 2, '2019-03-16 09:21:41', '2019-03-16 09:21:41'),
(403, 81, 70, 3, '2019-03-16 09:21:42', '2019-03-16 09:21:42'),
(404, 81, 71, 4, '2019-03-16 09:21:42', '2019-03-16 09:21:42'),
(405, 81, 69, 5, '2019-03-16 09:21:42', '2019-03-16 09:21:42'),
(406, 82, 57, 1, '2019-03-16 09:21:47', '2019-03-16 09:21:47'),
(407, 82, 54, 2, '2019-03-16 09:21:47', '2019-03-16 09:21:47'),
(408, 82, 53, 3, '2019-03-16 09:21:47', '2019-03-16 09:21:47'),
(409, 82, 56, 4, '2019-03-16 09:21:47', '2019-03-16 09:21:47'),
(410, 82, 55, 5, '2019-03-16 09:21:47', '2019-03-16 09:21:47'),
(411, 83, 67, 1, '2019-03-16 09:21:58', '2019-03-16 09:21:58'),
(412, 83, 63, 2, '2019-03-16 09:21:58', '2019-03-16 09:21:58'),
(413, 83, 65, 3, '2019-03-16 09:21:58', '2019-03-16 09:21:58'),
(414, 83, 64, 4, '2019-03-16 09:21:59', '2019-03-16 09:21:59'),
(415, 83, 66, 5, '2019-03-16 09:21:59', '2019-03-16 09:21:59'),
(416, 84, 58, 1, '2019-03-16 09:22:07', '2019-03-16 09:22:07'),
(417, 84, 62, 2, '2019-03-16 09:22:07', '2019-03-16 09:22:07'),
(418, 84, 60, 3, '2019-03-16 09:22:07', '2019-03-16 09:22:07'),
(419, 84, 61, 4, '2019-03-16 09:22:07', '2019-03-16 09:22:07'),
(420, 84, 59, 5, '2019-03-16 09:22:07', '2019-03-16 09:22:07'),
(421, 85, 18, 1, '2019-03-16 09:22:11', '2019-03-16 09:22:11'),
(422, 85, 20, 2, '2019-03-16 09:22:11', '2019-03-16 09:22:11'),
(423, 85, 22, 3, '2019-03-16 09:22:11', '2019-03-16 09:22:11'),
(424, 85, 19, 4, '2019-03-16 09:22:11', '2019-03-16 09:22:11'),
(425, 85, 21, 5, '2019-03-16 09:22:11', '2019-03-16 09:22:11'),
(426, 86, 69, 1, '2019-03-20 09:10:56', '2019-03-20 09:10:56'),
(427, 86, 70, 2, '2019-03-20 09:10:56', '2019-03-20 09:10:56'),
(428, 86, 72, 3, '2019-03-20 09:10:56', '2019-03-20 09:10:56'),
(429, 86, 71, 4, '2019-03-20 09:10:56', '2019-03-20 09:10:56'),
(430, 86, 68, 5, '2019-03-20 09:10:56', '2019-03-20 09:10:56'),
(431, 87, 55, 1, '2019-03-20 09:11:08', '2019-03-20 09:11:08'),
(432, 87, 53, 2, '2019-03-20 09:11:08', '2019-03-20 09:11:08'),
(433, 87, 57, 3, '2019-03-20 09:11:08', '2019-03-20 09:11:08'),
(434, 87, 56, 4, '2019-03-20 09:11:08', '2019-03-20 09:11:08'),
(435, 87, 54, 5, '2019-03-20 09:11:08', '2019-03-20 09:11:08'),
(436, 88, 66, 1, '2019-03-20 09:11:39', '2019-03-20 09:11:39'),
(437, 88, 64, 2, '2019-03-20 09:11:39', '2019-03-20 09:11:39'),
(438, 88, 65, 3, '2019-03-20 09:11:39', '2019-03-20 09:11:39'),
(439, 88, 63, 4, '2019-03-20 09:11:39', '2019-03-20 09:11:39'),
(440, 88, 67, 5, '2019-03-20 09:11:39', '2019-03-20 09:11:39'),
(441, 89, 62, 1, '2019-03-20 09:12:10', '2019-03-20 09:12:10'),
(442, 89, 58, 2, '2019-03-20 09:12:10', '2019-03-20 09:12:10'),
(443, 89, 60, 3, '2019-03-20 09:12:10', '2019-03-20 09:12:10'),
(444, 89, 61, 4, '2019-03-20 09:12:10', '2019-03-20 09:12:10'),
(445, 89, 59, 5, '2019-03-20 09:12:10', '2019-03-20 09:12:10'),
(446, 90, 22, 1, '2019-03-20 09:12:41', '2019-03-20 09:12:41'),
(447, 90, 20, 2, '2019-03-20 09:12:41', '2019-03-20 09:12:41'),
(448, 90, 19, 3, '2019-03-20 09:12:41', '2019-03-20 09:12:41'),
(449, 90, 18, 4, '2019-03-20 09:12:41', '2019-03-20 09:12:41'),
(450, 90, 21, 5, '2019-03-20 09:12:41', '2019-03-20 09:12:41');

-- --------------------------------------------------------

--
-- Table structure for table `users`
--

CREATE TABLE `users` (
  `id` int(11) NOT NULL,
  `name` varchar(255) NOT NULL,
  `email` varchar(255) NOT NULL,
  `password` varchar(255) NOT NULL,
  `remember_token` varchar(255) DEFAULT NULL,
  `created_at` timestamp NULL DEFAULT NULL,
  `updated_at` timestamp NULL DEFAULT NULL,
  `role_id` int(11) DEFAULT NULL,
  `is_finish_example` int(11) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=latin1;

--
-- Dumping data for table `users`
--

INSERT INTO `users` (`id`, `name`, `email`, `password`, `remember_token`, `created_at`, `updated_at`, `role_id`, `is_finish_example`) VALUES
(1, 'Abdil Tegar Arifin', 'abdiltegar12@gmail.com', '$2y$10$zhNUpS.q.iYk9GcKij3YpeTNrwFmEW1VCVUXs/hjUPqr5EjnTASoO', 'IhTeynnMEwnWxq2sJeuBjxFAH68fczjPAswhbtUheNLYO9bqXMxTlN2u2dL1', '2018-12-14 02:30:33', '2018-12-14 02:30:33', 1, NULL),
(2, 'Muhammad Abdis Salim', 'abdis@mail.com', '$2y$10$TPZwA/IKuxRgNQ/ZHm9D7eVaR93PUE6IlGY8cugXUf8ziIBvSnAfe', 'x5uWWUFPJHJsfpWqAyeMiOISonV0mvWK5FR5MgmfsE8VkbfU8OqfBx07Cw6Q', '2018-12-23 05:58:30', '2019-03-16 08:37:59', NULL, 1),
(4, 'Wahyu Nur Salam', 'wahyunur@mail.com', '$2y$10$YkGbBpIW.mF5xP1yyMnTUu.kpJyaZGwOnQ.gHf3YZ401Ct1plj1Fa', 'bKVf2jBz91rr19sNrBcNV4YE3PqaHFkxtP0x3RwaRCJDETbmVQFSQNXwgvlp', '2019-02-16 08:38:49', '2019-02-16 08:38:49', NULL, NULL);

--
-- Indexes for dumped tables
--

--
-- Indexes for table `answers`
--
ALTER TABLE `answers`
  ADD PRIMARY KEY (`id`),
  ADD KEY `fk_question_answer_idx` (`question_id`);

--
-- Indexes for table `answer_examples`
--
ALTER TABLE `answer_examples`
  ADD PRIMARY KEY (`id`),
  ADD KEY `fk_question_answer_examples` (`question_example_id`);

--
-- Indexes for table `courses`
--
ALTER TABLE `courses`
  ADD PRIMARY KEY (`id`),
  ADD KEY `fk_group_course_course` (`course_group_id`);

--
-- Indexes for table `course_configs`
--
ALTER TABLE `course_configs`
  ADD PRIMARY KEY (`id`),
  ADD KEY `fk_course_course_configs` (`course_id`);

--
-- Indexes for table `course_groups`
--
ALTER TABLE `course_groups`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `dificulties`
--
ALTER TABLE `dificulties`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `distincties`
--
ALTER TABLE `distincties`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `questions`
--
ALTER TABLE `questions`
  ADD PRIMARY KEY (`id`),
  ADD KEY `department_question_idx` (`course_id`),
  ADD KEY `fk_dificulties_questions` (`dificulty_id`),
  ADD KEY `fk_distincties_questions` (`distincty_id`);

--
-- Indexes for table `question_examples`
--
ALTER TABLE `question_examples`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `roles`
--
ALTER TABLE `roles`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `tests`
--
ALTER TABLE `tests`
  ADD PRIMARY KEY (`id`),
  ADD KEY `fk_user_test_idx` (`user_id`),
  ADD KEY `fk_recommended_department_test_idx` (`course_id`);

--
-- Indexes for table `test_answers`
--
ALTER TABLE `test_answers`
  ADD PRIMARY KEY (`id`),
  ADD KEY `fk_test_test_answer_idx` (`test_id`),
  ADD KEY `fk_question_test_answer_idx` (`question_id`);

--
-- Indexes for table `test_questions`
--
ALTER TABLE `test_questions`
  ADD PRIMARY KEY (`id`),
  ADD KEY `fk_tests_test_questions` (`test_id`),
  ADD KEY `fk_questions_test_questions` (`question_id`);

--
-- Indexes for table `test_question_answers`
--
ALTER TABLE `test_question_answers`
  ADD PRIMARY KEY (`id`),
  ADD KEY `fk_test_questions_test_question_answers` (`test_question_id`),
  ADD KEY `fk_answers_test_question_answers` (`answer_id`);

--
-- Indexes for table `users`
--
ALTER TABLE `users`
  ADD PRIMARY KEY (`id`),
  ADD KEY `fk_role_user_idx` (`role_id`);

--
-- AUTO_INCREMENT for dumped tables
--

--
-- AUTO_INCREMENT for table `answers`
--
ALTER TABLE `answers`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=88;

--
-- AUTO_INCREMENT for table `answer_examples`
--
ALTER TABLE `answer_examples`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=21;

--
-- AUTO_INCREMENT for table `courses`
--
ALTER TABLE `courses`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=10;

--
-- AUTO_INCREMENT for table `course_configs`
--
ALTER TABLE `course_configs`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=6;

--
-- AUTO_INCREMENT for table `course_groups`
--
ALTER TABLE `course_groups`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=6;

--
-- AUTO_INCREMENT for table `dificulties`
--
ALTER TABLE `dificulties`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=4;

--
-- AUTO_INCREMENT for table `distincties`
--
ALTER TABLE `distincties`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=4;

--
-- AUTO_INCREMENT for table `questions`
--
ALTER TABLE `questions`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=24;

--
-- AUTO_INCREMENT for table `question_examples`
--
ALTER TABLE `question_examples`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=5;

--
-- AUTO_INCREMENT for table `roles`
--
ALTER TABLE `roles`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=2;

--
-- AUTO_INCREMENT for table `tests`
--
ALTER TABLE `tests`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=19;

--
-- AUTO_INCREMENT for table `test_answers`
--
ALTER TABLE `test_answers`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=91;

--
-- AUTO_INCREMENT for table `test_questions`
--
ALTER TABLE `test_questions`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=91;

--
-- AUTO_INCREMENT for table `test_question_answers`
--
ALTER TABLE `test_question_answers`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=451;

--
-- AUTO_INCREMENT for table `users`
--
ALTER TABLE `users`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=5;

--
-- Constraints for dumped tables
--

--
-- Constraints for table `answers`
--
ALTER TABLE `answers`
  ADD CONSTRAINT `fk_question_answer` FOREIGN KEY (`question_id`) REFERENCES `questions` (`id`) ON DELETE CASCADE ON UPDATE CASCADE;

--
-- Constraints for table `answer_examples`
--
ALTER TABLE `answer_examples`
  ADD CONSTRAINT `fk_question_answer_examples` FOREIGN KEY (`question_example_id`) REFERENCES `question_examples` (`id`) ON DELETE NO ACTION ON UPDATE NO ACTION;

--
-- Constraints for table `courses`
--
ALTER TABLE `courses`
  ADD CONSTRAINT `fk_group_course_course` FOREIGN KEY (`course_group_id`) REFERENCES `course_groups` (`id`) ON DELETE NO ACTION ON UPDATE NO ACTION;

--
-- Constraints for table `course_configs`
--
ALTER TABLE `course_configs`
  ADD CONSTRAINT `fk_course_course_configs` FOREIGN KEY (`course_id`) REFERENCES `courses` (`id`) ON DELETE NO ACTION ON UPDATE NO ACTION;

--
-- Constraints for table `questions`
--
ALTER TABLE `questions`
  ADD CONSTRAINT `fk_courses_questions` FOREIGN KEY (`course_id`) REFERENCES `courses` (`id`) ON DELETE NO ACTION ON UPDATE NO ACTION,
  ADD CONSTRAINT `fk_dificulties_questions` FOREIGN KEY (`dificulty_id`) REFERENCES `dificulties` (`id`) ON DELETE NO ACTION ON UPDATE NO ACTION,
  ADD CONSTRAINT `fk_distincties_questions` FOREIGN KEY (`distincty_id`) REFERENCES `distincties` (`id`) ON DELETE NO ACTION ON UPDATE NO ACTION;

--
-- Constraints for table `tests`
--
ALTER TABLE `tests`
  ADD CONSTRAINT `fk_courset_test` FOREIGN KEY (`course_id`) REFERENCES `courses` (`id`) ON DELETE NO ACTION ON UPDATE NO ACTION,
  ADD CONSTRAINT `fk_user_test` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`) ON DELETE CASCADE ON UPDATE CASCADE;

--
-- Constraints for table `test_answers`
--
ALTER TABLE `test_answers`
  ADD CONSTRAINT `fk_question_test_answer` FOREIGN KEY (`question_id`) REFERENCES `questions` (`id`) ON DELETE NO ACTION ON UPDATE NO ACTION,
  ADD CONSTRAINT `fk_test_test_answer` FOREIGN KEY (`test_id`) REFERENCES `tests` (`id`) ON DELETE CASCADE ON UPDATE CASCADE;

--
-- Constraints for table `test_questions`
--
ALTER TABLE `test_questions`
  ADD CONSTRAINT `fk_questions_test_questions` FOREIGN KEY (`question_id`) REFERENCES `questions` (`id`) ON DELETE NO ACTION ON UPDATE NO ACTION,
  ADD CONSTRAINT `fk_tests_test_questions` FOREIGN KEY (`test_id`) REFERENCES `tests` (`id`) ON DELETE NO ACTION ON UPDATE NO ACTION;

--
-- Constraints for table `test_question_answers`
--
ALTER TABLE `test_question_answers`
  ADD CONSTRAINT `fk_answers_test_question_answers` FOREIGN KEY (`answer_id`) REFERENCES `answers` (`id`) ON DELETE NO ACTION ON UPDATE NO ACTION,
  ADD CONSTRAINT `fk_test_questions_test_question_answers` FOREIGN KEY (`test_question_id`) REFERENCES `test_questions` (`id`) ON DELETE NO ACTION ON UPDATE NO ACTION;

--
-- Constraints for table `users`
--
ALTER TABLE `users`
  ADD CONSTRAINT `fk_role_user` FOREIGN KEY (`role_id`) REFERENCES `roles` (`id`) ON DELETE NO ACTION ON UPDATE NO ACTION;
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
