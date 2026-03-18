import cirq
q0 = cirq.LineQubit(0)

c = cirq.Circuit(cirq.Z(q0).with_tags("ignore"), cirq.measure(q0))


context = cirq.TransformerContext(tags_to_ignore=("ignore",))

c1 = cirq.drop_diagonal_before_measurement(c, context=context)

assert c == c1
