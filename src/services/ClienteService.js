const bcrypt = require("bcrypt");
const db = require("../models/db");

const registrarCliente = async (datos) => {
  const { nombre_cliente, apellido_cliente, direccion_cliente, telefono_cliente, correo_cliente, contrasena, historial_servicios } = datos;

  if (!nombre_cliente || !apellido_cliente || !direccion_cliente || !telefono_cliente || !correo_cliente || !contrasena) {
    throw new Error("Faltan campos por completar");
  }

  const hashedPassword = await bcrypt.hash(contrasena, 10);
  const sql = `
    INSERT INTO cliente 
    (nombre_cliente, apellido_cliente, direccion_cliente, telefono_cliente, correo_cliente, contrasena, historial_servicios)
    VALUES (?, ?, ?, ?, ?, ?, ?)
  `;

  return new Promise((resolve, reject) => {
    db.query(sql, [nombre_cliente, apellido_cliente, direccion_cliente, telefono_cliente, correo_cliente, hashedPassword, historial_servicios || ""], (err, result) => {
      if (err) reject(err);
      else resolve(result);
    });
  });
};

module.exports = { registrarCliente };
