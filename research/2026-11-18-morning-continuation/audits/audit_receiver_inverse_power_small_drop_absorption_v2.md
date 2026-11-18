# Independent audit of IPC29 v2

18 November 2026. Exact source blob db8c9203f44687ac3ae0aa43d25e0c468d6f030d, receiver_inverse_power_small_drop_absorption.md. Previous IPC29 v1 review de590a44a94b18d78daf6ee6fbf93eec7fc3597b. Outcome: the revised cutoff and the original marked inequality check.

Along the segment from \(u\) to \(u'\), the hypothesis \((p+1)m/q\le\min(1,V(u')/V(u))\) gives nonnegative second derivative of \(\log(V(\cdot)-(m/q)V(u))\). Its tangent is \(L(u)\Delta u/(1-m/q)\). Applying \(z-1\ge\log z\) to \(z=g(V'/V-m/q)/(1-m/q)\), where \(V'=V(u')\) only in this displayed ratio, gives the exact nonlinear compensated bound \((q-m)\log g\). Positive latent conditioning and the positive constant portion of a soft cap preserve it.

For a log-squared channel \(m=m_0\exp[-D\log^2(2+|w|h^{-1/\sigma})]\), the global sufficient condition \(m/q\le v_{\min}/(p+1)\) is indeed guaranteed for every \(|w|>r_B\) once
\[
 D\log^2(2+r_B h^{-1/\sigma})\ge
 \log\!\frac{m_0(p+1)}{q_{\rm lo}v_{\min}} .
\]
The revised expression retains \(p+1\) also when \(B,p\) vary independently. If the right side is negative, the displayed condition is automatically true. With \(p=B\), \(v_{\min}=2^{-B}\) and fixed positive amplitudes, its positive square root has leading order \(\sqrt B\). The separate actual source increment modulus, valid on the covered genuine stopped states, remains necessary to justify the small-radius half of the example. The coarse and exterior costs remain outside this one-mark statement.
