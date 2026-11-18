# Independent review of PFC29 v1

Candidate: “A pathwise focal exclusion and a finite-cost conditioned spatial experiment”, Git blob 74f39eb08389f0663de583edd7652871c21b5619. This review concerns the native MCF experiment, its original costs and the conditioned Hellinger affinity in this candidate. It uses MCF v1 6089f1d8d659daccad4dc4132495015b6910bfac, PCL v1 220cbeaefadbd7f3d512ba72298355b5877ae06d and JOC29 v1 b53a8c1097b9c16db529e13c9cad2c7d1fc3dbab.

**Verdict. NO_GAP_FOUND in the stated compact, shortened-band estimates (1)–(3).** The condition on the budget requires a strictly positive band long enough for the chosen fixed budget. Both spatial observations in the argument use the same physical time and horizon.

## Reconstruction of the event

Write \(u=\tau_*e^{-z}\), \(t_f=T-\tau_*e^{-M}\) and \(q(s)=\log(\tau_* /(T-s))\). Fix a common initial velocity bound \(B\). Under each native conditional future the probability of leaving the unit velocity ball about its starting velocity by \(t_f\) is at most \(C(t_f-t)\). Indeed, at any fixed splitting radius below one the upper full stable row bounds the compensator of the outer marks by \(C(t_f-t)\). The compensated inner velocity has squared maximal expectation at most \(C(t_f-t)\) by its finite small-jump second moment. Evenness centers the annular compensation. These estimates hold with constants independent of the past in the specified native kernels. The union bound for the two departures costs \(C\tau_*e^{-z}\) and does not use independence.

On the complementary event the exact flight identity gives
\[
 |X_s^0-X_s^1|\le |F_0-F_1|+2B(T-s)+2(s-t).
\]
For \(q(s)\in[z,z+\ell]\), \(q(s)\le bz\) and \(d_{q(s)}\ge c_d e^{-c_{\rm sep}bz}\). The separation bound above is at most \(c_de^{-c_{\rm sep}bz}/4+2(B+1)\tau_*e^{-z}\). It is strictly less than the PCL factor \(3d_{q(s)}\) for large \(z\), uniformly on this band, since \(c_{\rm sep}b<1\). This step concerns actual spatial positions, starting from the two nearby forecasts. PCL separates the two opposite good sets at that same \(s\), so at least one raw bad-level indicator is one. The common ground has positive minimum on \(B_{B+1}\), and the coefficient of the raw indicator is bounded below by \(m_-\). The remaining MCF displacement costs are nonnegative. Integration with \(ds/(T-s)=dq\) yields a lower bound \(c\ell\) on the true combined future costs, proving (1). The entire band and compact tube have to be inside the native range of the given classical approximation. The initial compact-position and velocity restrictions guarantee spatial compactness of this good event through its finite flight.

## Budgets and observations

Take conditional futures independently, given their individual exact histories. Historical costs are already included in the total budget. Thus on \(C_0\cap C_1\) the sum of the two future increments is at most \(2K\). If \(2K<c\ell\), (1) bounds this probability by \(Ce^{-z}\). The product probability equals \(D_0(t)D_1(t)\). This statement applies to the prescribed conditional kernels including birth data, accumulated cost and actual poststate when relevant. For disintegrated ordinary laws its natural formulation is almost everywhere. At \(z=M\) the band has length zero and (2) yields no budget conclusion.

For an ordinary gate measurable at observation time, the \(D_i\)-weighted marginal is the forecast marginal of the unnormalized restriction to \(C_i\) and that gate. Any two forecasts in \(B_r(y)\) are within \(2r\le2\rho_z\). Integration of (2) against the two independent restricted histories gives the product estimate for the normalized ball-blur densities. Their unweighted marginals have total masses at most one, so \(\int\sqrt{P_0P_1}\le1\), giving \(\int\sqrt{Q_0Q_1}\le C e^{-z/2}\). This does not require any forecast density before the blur or any particular lower bound on the mass surviving the compact gate.

Finally MCF6 and Markov's inequality remove a horizon set of measure at most \(C/L\) in the prescribed limit/range. On the remaining horizons \(p_i\ge 1-L/K\). The path law conditioned on \(C_i\) has density \(1_{C_i}/p_i\) and entropy \(-\log p_i\). For \(K>2L\) this is at most \(2L/K\) and the affinity normalization costs \((p_0p_1)^{-1/2}\le(1-L/K)^{-1}\). The resulting estimate concerns this particular compact gate, finite prefix, blur, and conditioning at each chosen horizon. It proves neither an unconditional lower bound on the same spatial face nor validity of an even-row barrier under path-budget conditioning. The full Hölder target remains open.
