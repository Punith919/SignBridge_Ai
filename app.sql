-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Host: localhost
-- Generation Time: Mar 28, 2026 at 08:37 AM
-- Server version: 10.4.28-MariaDB
-- PHP Version: 8.2.4

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Database: `app`
--

-- --------------------------------------------------------

--
-- Table structure for table `feedback`
--

CREATE TABLE `feedback` (
  `id` int(11) NOT NULL,
  `user_id` int(11) DEFAULT NULL,
  `user_name` varchar(255) DEFAULT NULL,
  `email` varchar(255) DEFAULT NULL,
  `category` varchar(100) DEFAULT NULL,
  `message` text NOT NULL,
  `rating` int(11) DEFAULT NULL,
  `created_at` datetime DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `feedback`
--

INSERT INTO `feedback` (`id`, `user_id`, `user_name`, `email`, `category`, `message`, `rating`, `created_at`) VALUES
(3, 9, 'Venkat', 'venkat23@gmail.com', 'General Feedback', 'This is the best app for beginners to learn sign language and detect signs', 5, '2026-03-12 10:48:23'),
(4, NULL, NULL, NULL, 'Feedback', 'Test feedback 5', 5, '2026-03-13 16:03:37'),
(6, NULL, NULL, NULL, 'Feedback', 'Final test', 5, '2026-03-13 16:22:34'),
(10, 14, 'Ram', 'ram23@gmail.com', 'General Feedback', 'Hi', 5, '2026-03-24 10:25:36'),
(11, 16, 'Surya ', 'surya23@gmail.com', 'General Feedback', 'Super', 5, '2026-03-28 10:02:51');

-- --------------------------------------------------------

--
-- Table structure for table `logandreg`
--

CREATE TABLE `logandreg` (
  `id` int(255) NOT NULL,
  `fullname` varchar(255) NOT NULL,
  `email` varchar(255) NOT NULL,
  `password` varchar(255) NOT NULL,
  `profile_photo` text DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `logandreg`
--

INSERT INTO `logandreg` (`id`, `fullname`, `email`, `password`, `profile_photo`) VALUES
(2, 'Karthik', 'Karthik@example.com', '123456', NULL),
(3, 'Sai', 'sai@gmail.com', '$2b$12$s9SmYRDFKSb3fplBBHnc7.rAUCxF8OVani5uaBe9sUWR1CiqT6lKm', NULL),
(4, 'Sai Krishna', 'sai123@gmail.com', '$2b$12$9SupFZyY61RfJtyrW.SWsOQ28w8xAYc8dVc6wP5DTtSZkHJKbunqa', NULL),
(5, 'Punithsai', 'punithsai234@gmail.com', '$2b$12$/LxLHNW0eTbIaeOoRlYZNuv6RBdfrRPneWqTyavT7d3vw6W71sE9S', NULL),
(6, 'Rahul singh', 'rahulsingh1922@gmail.com', '$2b$12$oR6wJ1GQuPTfrNhXD0aorO4R1QPHa8itAGxnGmGeq/YDBZ.tNY6aq', NULL),
(7, 'Allu Arjun', 'allu22@gmail.com', '$2b$12$VUbJSZ2AlPyePrYtZGh82eEJA.uiLr81JO.E6/IGcQrEaVaYo7G2y', NULL),
(8, 'Jashwanth', 'jashwanth23@gmail.com', '$2b$12$1FnsbQ2diBNSAmQM5mQ8pe.8q2h/DQvdG2OfiQ0rdo3ZPjW/yc7Xy', NULL),
(9, 'Venkat', 'venkat23@gmail.com', '$2b$12$MqzldI85plBLqUWgRXxE8uQvrqCUHyvEVCuQAgbPT6uiykjVF9jiW', NULL),
(10, 'Tom holland', 'tomspidy23@gmail.com', '$2b$12$GrmCTAUeSjdKTKN7NKXDgudocImH3GLpeZjFos2R9jppfiO7.eVlm', NULL),
(11, 'Punithsai', 'punithsai2005@gmail.com', '$2b$12$OHmshJmmjHyiyuNiITbZtOcAZs/0JYMeAYgBnIk0prU0KQEgq7zKa', NULL),
(12, 'Harish', 'harish23@gmail.com', '$2b$12$RBqSfDf.xDtIZgCl2HS.qOY6UXWB3P5zqEPhBC.sDgtfCLejK0o46', NULL),
(13, 'Naveen', 'naveen123@gmail.com', '$2b$12$6mfVb.J6TPx5Hxt52NNWmuOl.vFz3V.B.5BJNgJWf3YZCvw9Mo7T6', NULL),
(14, 'Ram', 'ram23@gmail.com', '$2b$12$NF8fv2OwOdfm1GG604DgE.UFP0PrvhFt58CwvAjWDZyOMkLCbQxsy', NULL),
(16, 'Surya ', 'surya23@gmail.com', '$2b$12$Ki8i.CZHwJkjIQOrTxBfl.XcZgojj7nJAdkwsbENjjflA.x75X7Hq', NULL),
(17, 'Dhoni', 'dhoni07@gmail.com', '$2b$12$U5IDh/6F2d7qdji0wwHkn.RlMzC.grW2NwwgyhnePcQ/LSqq6jDB.', NULL);

-- --------------------------------------------------------

--
-- Table structure for table `posts`
--

CREATE TABLE `posts` (
  `id` int(11) NOT NULL,
  `user_id` int(11) DEFAULT NULL,
  `user_name` varchar(255) DEFAULT NULL,
  `title` varchar(255) DEFAULT NULL,
  `content` text DEFAULT NULL,
  `category` varchar(255) DEFAULT NULL,
  `likes_count` int(11) DEFAULT NULL,
  `created_at` datetime DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `posts`
--

INSERT INTO `posts` (`id`, `user_id`, `user_name`, `title`, `content`, `category`, `likes_count`, `created_at`) VALUES
(1, 14, 'Ram', 'the best', 'this is the best beginner app', 'General', 0, '2026-03-25 10:08:03');

-- --------------------------------------------------------

--
-- Table structure for table `user_profiles`
--

CREATE TABLE `user_profiles` (
  `id` int(11) NOT NULL,
  `user_id` int(11) NOT NULL,
  `fullname` varchar(255) DEFAULT NULL,
  `email` varchar(255) DEFAULT NULL,
  `phone_number` varchar(20) DEFAULT NULL,
  `date_of_birth` date DEFAULT NULL,
  `updated_at` timestamp NOT NULL DEFAULT current_timestamp() ON UPDATE current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `user_profiles`
--

INSERT INTO `user_profiles` (`id`, `user_id`, `fullname`, `email`, `phone_number`, `date_of_birth`, `updated_at`) VALUES
(1, 4, 'Mahesh', 'sai123@gmail.com', '9390252302', '2003-07-27', '2026-03-27 04:29:42'),
(2, 8, 'Jashwanth', 'jashwanth23@gmail.com', '3467894134', '2026-03-27', '2026-03-27 07:56:47'),
(3, 16, 'Surya ', 'surya23@gmail.com', '9390252302', '2005-03-28', '2026-03-28 04:39:00');

--
-- Indexes for dumped tables
--

--
-- Indexes for table `feedback`
--
ALTER TABLE `feedback`
  ADD PRIMARY KEY (`id`),
  ADD KEY `user_id` (`user_id`),
  ADD KEY `ix_feedback_id` (`id`);

--
-- Indexes for table `logandreg`
--
ALTER TABLE `logandreg`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `posts`
--
ALTER TABLE `posts`
  ADD PRIMARY KEY (`id`),
  ADD KEY `user_id` (`user_id`),
  ADD KEY `ix_posts_id` (`id`);

--
-- Indexes for table `user_profiles`
--
ALTER TABLE `user_profiles`
  ADD PRIMARY KEY (`id`),
  ADD KEY `user_id` (`user_id`);

--
-- AUTO_INCREMENT for dumped tables
--

--
-- AUTO_INCREMENT for table `feedback`
--
ALTER TABLE `feedback`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=12;

--
-- AUTO_INCREMENT for table `logandreg`
--
ALTER TABLE `logandreg`
  MODIFY `id` int(255) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=18;

--
-- AUTO_INCREMENT for table `posts`
--
ALTER TABLE `posts`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=2;

--
-- AUTO_INCREMENT for table `user_profiles`
--
ALTER TABLE `user_profiles`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=4;

--
-- Constraints for dumped tables
--

--
-- Constraints for table `feedback`
--
ALTER TABLE `feedback`
  ADD CONSTRAINT `feedback_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `logandreg` (`id`);

--
-- Constraints for table `posts`
--
ALTER TABLE `posts`
  ADD CONSTRAINT `posts_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `logandreg` (`id`);

--
-- Constraints for table `user_profiles`
--
ALTER TABLE `user_profiles`
  ADD CONSTRAINT `user_profiles_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `logandreg` (`id`);
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
