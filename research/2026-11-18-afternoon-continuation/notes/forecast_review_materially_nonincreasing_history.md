# Independent audit of MND30 v2

**18 November 2026.** Source audited: MND30 v2, blob
\`62b4264cc29fabe4f55534a108f30059861214dd\`,
\`notes/scalar_materially_nonincreasing_history_and_receiver_interface.md\`.

**Verdict: NO_GAP_FOUND in the declared auxiliary scope.** The actual history
modification preserves the increasing native clock and every true physical
jump increment. Its unweighted signed complete-current comparison is
conditional on the same exact weak-current interface explicitly declared in
MTR30. It is not a proof of moderate-risk coercivity.

## 1. Pathwise identities

For the actual original path and box stop, put
\(A=\delta^{-1}\int|TH|\), \(P=2\delta^{-1}\int(TH)_+\), and stop at
the honest continuous first passage \(A=k\). Then \(0\le P\le2A\);
\(H^\downarrow=H-\delta P\) has material record derivative
\(TH-2(TH)_+=-|TH|\). Because \(P\) is continuous and is retained unchanged
at each true physical receiver, \(\Delta H^\downarrow=\Delta H\), including
the two marks used in an original even-row pairing.

From \(dH=dM-dK\), direct subtraction gives
\(dH^\downarrow=dM-[dK+2(TH)_+dt]\). The new clock is increasing and
dominates the original one. This is the precise improvement over signed
material compensation. No derivative of a history-forgotten phase field
is used.

## 2. Population and gate costs

On retained paths,
\(e^P-1\le2e^{2k}A\), while Markov's inequality gives
\(\mathbb P(A\ge k)\le D/(k\delta)\).
Multiplication by the actual uniform exponential ceiling proves (7).
The additional continuous source is \(2g e^P(TH)_+/\delta\);
its total mass and the true gate-receiver weight give (8). The gate is
continuous, so \(P\le2k\) still holds at its actual receiver. The estimates
do not control an unbounded optimized receiving first variation by mass
alone, and the source says this explicitly.

The two inputs agree at time zero. Their masses satisfy (9) without
discarding history or identifying different incoming records.

## 3. Complete-current comparison

The four-term homogeneous concave source identity of MTR applies after
taking the common positive part of the two actual latent input measures.
The choice of that latent common part is made before observing the Gaussian
or seeded channel. The risk and integrated Gaussian-production differences
are therefore bounded by \(C M^{1-p}\varepsilon^p\). The signed complete
balances give (10), with their true gate, source, and box terms included.
The seeded transport correction has the stated
\(C M\zeta^p\log(T_*/r_f)\) form.

This comparison is unweighted in age and bounds the absolute value of one
signed full-current integral. It does not bound the integral of the
absolute native-current difference, nor any isolated positive reserve.
At fixed horizon and equal scales \(\delta=c\alpha\), the bounds
\(D=O_T(\alpha)\), \(g_*\le e^{C_T/c}\) yield the asserted
\(O_T(c^{-p})\) error. Taking \(k=c^{-a}\), \(0<a<1\), gives
\(O_T(c^{-p(1-a)})\) with all choices fixed before the classical and
alpha limits.

## 4. Receiver factoring and the version correction

The physical jump ratio uses the original phase weight \(g_i\), because
the multiplier \(e^{P_i}\) is identical at the two endpoints. It can
therefore be absorbed into the positive sender measure. With the sending
dual \(C_i^\downarrow\) already in the flux (12), the correct normalized
factor is
\[
e^{u_i+a_i^C}-1-u_i.
\]
The unnormalized expression is correct against the corresponding flux
without \(C_i^\downarrow\). Version 2 makes this distinction explicit;
I independently identified the same normalization issue while reviewing
version 1.

The exact OHE identity \(g_0(y)g_1(y)=\mathfrak k(y)\) consequently remains
an identity for the phase receiver variables in the common-receiver
minimization. If the entire receiving history weights are used instead,
their product is only between \(\mathfrak k\) and \(e^{4k}\mathfrak k\),
as stated. No equality between different incoming histories is assumed.

## 5. Remaining obligation

The modification creates a history process with an additional genuine
gate. It does not create a new phase solution with \(TH^\downarrow\le0\).
A useful coercivity theorem must retain or independently pay that gate,
and must act on this actual history experiment. The original increasing
clock is available only on the retained paths. MND30 correctly leaves
these requirements and the unrestricted mathematical target open.
