from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, transpile
from qiskit_aer import AerSimulator

def helper_layer_1():
    # 创建一个包含 2 个量子比特和 2 个经典比特的子电路
    sub_qc = QuantumCircuit(2, 2)
    sub_qc.h(0)
    return sub_qc.to_instruction()

def helper_nested_a():
    # 【修复 1】: 将经典比特数量从 1 改为 2。
    # 因为 helper_layer_1 指令需要 2 个经典比特，所以这个父电路至少需要有 2 个经典比特。
    sub_qc = QuantumCircuit(3, 2) 
    
    # 【修复 2】: 修正经典比特的映射。
    # 将原来的错误映射 [0, 0] 改为互不相同的 [0, 1]，避免复用同一个经典比特。
    sub_qc.append(helper_layer_1(), [1, 2],[0, 1])
    return sub_qc.to_instruction()

def main():
    qr = QuantumRegister(7, 'q')
    cr = ClassicalRegister(4, 'c')
    qc = QuantumCircuit(qr, cr)

    # 【修复 3】: 修正顶层调用的参数。
    # 因为 helper_nested_a 现在是一个包含 3个量子比特和 2个经典比特的指令 (3, 2)。
    # 对应的，我们需要为其提供 2 个经典比特进行映射（例如 [cr[1], cr[2]]），而不再是原来的 [cr[1]]。
    qc.append(helper_nested_a(), [qr[1], qr[2], qr[5]], [cr[1], cr[2]])
    
    return qc

if __name__ == "__main__":
    backend = AerSimulator()
    qc = main()
    
    qc.measure_all()
    
    print("正在进行转译 (Transpiling)...")
    # 现在在 optimization_level=2 下转译不会再引发 Rust panic 崩溃了
    compiled_circ = transpile(qc, backend, optimization_level=2)
    print("转译成功！")
    
    # 你可以取消下面这行的注释来查看编译后的电路图
    # print(compiled_circ.draw())