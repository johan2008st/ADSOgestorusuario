-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Servidor: 127.0.0.1
-- Tiempo de generación: 21-04-2026 a las 20:17:40
-- Versión del servidor: 10.4.32-MariaDB
-- Versión de PHP: 8.0.30

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Base de datos: `empresaa`
--

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `departamento`
--

CREATE TABLE `departamento` (
  `id_area` int(11) NOT NULL,
  `nombre_area` varchar(50) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Volcado de datos para la tabla `departamento`
--

INSERT INTO `departamento` (`id_area`, `nombre_area`) VALUES
(8, 'control de calidad'),
(9, 'recursos humanos'),
(10, 'sistemas'),
(11, 'contabilidad'),
(12, 'administracion'),
(13, 'cafeteria'),
(14, 'red de medios');

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `empleados`
--

CREATE TABLE `empleados` (
  `id_emple` int(11) NOT NULL,
  `doc_emple` varchar(50) NOT NULL,
  `nombre_emple` varchar(50) NOT NULL,
  `apellido_emple` varchar(50) NOT NULL,
  `cargo` varchar(50) NOT NULL,
  `salario_base` decimal(10,2) NOT NULL,
  `horas_extra` int(11) DEFAULT NULL,
  `bonificacion` decimal(10,2) NOT NULL,
  `salud` decimal(10,2) NOT NULL,
  `pension` decimal(10,0) NOT NULL,
  `salario_neto` decimal(10,2) NOT NULL,
  `idDep` int(11) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Volcado de datos para la tabla `empleados`
--

INSERT INTO `empleados` (`id_emple`, `doc_emple`, `nombre_emple`, `apellido_emple`, `cargo`, `salario_base`, `horas_extra`, `bonificacion`, `salud`, `pension`, `salario_neto`, `idDep`) VALUES
(11, '741852', 'Jesus ', 'Dueñas', 'administrador', 3544000.00, 8, 20000.00, 141760.00, 141760, 3260480.00, 9),
(13, '987654', 'Shelby', 'Vargas', 'administrador', 3715000.00, 5, 200000.00, 148600.00, 148600, 3417800.00, 10),
(14, '852741', 'David', 'David', 'gerente', 5227000.00, 9, 200000.00, 209080.00, 209080, 4808840.00, 9),
(15, '325652', 'Johan', 'Torres', 'administrador', 4215000.00, 5, 700000.00, 168600.00, 168600, 3877800.00, 11),
(16, '658856', 'Alejandro', 'Pato', 'contador', 2848000.00, 6, 30000.00, 113920.00, 113920, 2620160.00, 13);

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `ususarios`
--

CREATE TABLE `ususarios` (
  `id_ususario` int(11) NOT NULL,
  `usuario` varchar(50) DEFAULT NULL,
  `password` int(11) DEFAULT NULL,
  `rol` varchar(50) DEFAULT NULL,
  `documento` varchar(50) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Volcado de datos para la tabla `ususarios`
--

INSERT INTO `ususarios` (`id_ususario`, `usuario`, `password`, `rol`, `documento`) VALUES
(1, 'admin', 123456, 'administrador', NULL),
(2, 'Shelby', 123321, 'empleado', '987654'),
(3, 'David', 654987, 'empleado', '852741');

--
-- Índices para tablas volcadas
--

--
-- Indices de la tabla `departamento`
--
ALTER TABLE `departamento`
  ADD PRIMARY KEY (`id_area`);

--
-- Indices de la tabla `empleados`
--
ALTER TABLE `empleados`
  ADD PRIMARY KEY (`id_emple`),
  ADD UNIQUE KEY `doc_emple` (`doc_emple`),
  ADD KEY `id_dep` (`idDep`);

--
-- Indices de la tabla `ususarios`
--
ALTER TABLE `ususarios`
  ADD PRIMARY KEY (`id_ususario`);

--
-- AUTO_INCREMENT de las tablas volcadas
--

--
-- AUTO_INCREMENT de la tabla `departamento`
--
ALTER TABLE `departamento`
  MODIFY `id_area` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=15;

--
-- AUTO_INCREMENT de la tabla `empleados`
--
ALTER TABLE `empleados`
  MODIFY `id_emple` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=17;

--
-- AUTO_INCREMENT de la tabla `ususarios`
--
ALTER TABLE `ususarios`
  MODIFY `id_ususario` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=4;

--
-- Restricciones para tablas volcadas
--

--
-- Filtros para la tabla `empleados`
--
ALTER TABLE `empleados`
  ADD CONSTRAINT `empleados_ibfk_1` FOREIGN KEY (`idDep`) REFERENCES `departamento` (`id_area`);
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
