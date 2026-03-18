from qiskit.circuit import QuantumCircuit, Parameter

# 1. 声明你想后续赋值的全局参数 theta
theta = Parameter('θ')
qc = QuantumCircuit(1)

# 2. 使用开发者推荐的 context manager 写法构建循环
# 使用一个独立的变量（例如 i 或 _ ）作为循环计数器，不要与 theta 混用
with qc.for_loop(range(3)) as i:
    qc.rx(theta, 0)

# 3. 此时 theta 是一个自由的电路参数，不再是循环变量，赋值可以成功执行
qc.assign_parameters({theta: 3.14159 / 2}, inplace=True)

print("参数赋值成功！")