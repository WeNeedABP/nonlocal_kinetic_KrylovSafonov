# Monomial endpoint transfer and the remaining constant gate

Date: 2026-11-09 UTC. Author: /root/coefficient_potential.
Abbreviation: MET.
Status: **proved pair, path, and concave-correction inequalities;
conditional current reduction; no new restricted Hölder theorem claimed**.

The scalar/factorized kernel class already has the RF/SE/HHC Hölder
theorem in the repository. The purpose here is narrower: check whether
the new sublinear monomial can repair TSA's shifted-prior comparison.
It can, through a minimum-ENDPOINT weight. The exact remaining
corrected-functional constant is kept below; a large concave correction
is neither discarded nor automatically declared fatal.

## 1. A global colored pair inequality

Fix \(a_0,a_1>0\), \(p=a_0+a_1<1/2\), and
\(R(P)=\prod_iP_i^{a_i}\). For two positive colored density vectors
\(P,P'\), write
\[
x_i=P_i'/P_i,\quad K=R(P')/R(P)=\prod_i x_i^{a_i},\quad
D_{\rm s}=-(\nabla R(P')-\nabla R(P))\cdot(P'-P)\ge0.
                                                                    \tag{MET1}
\]
Let \(N_i=A_iP_i\), \(N_i'=A_i'P_i'\), with all four
coefficients in \([\ell,L]\), and assume \(c=\ell-pL>0\).
Then there is a finite constant depending only on the displayed
parameters such that
\[
\boxed{
-\sum_i(R_i(P')-R_i(P))(N_i'-N_i)
\ge\frac c2D_{\rm s}
 -C\min(R(P),R(P'))\sum_i a_i|A_i'-A_i|^2.}                  \tag{MET2}
\]
The coefficient is selected at the endpoint with larger \(P_i\):
\[
N_i'-N_i=A_i^*(P_i'-P_i)
                 +\min(P_i,P_i')(A_i'-A_i),                \tag{MET3}
\]
where \(A_i^*=A_i'\) if \(P_i'\ge P_i\), and \(A_i^*=A_i\)
otherwise. These selections are made independently for the two
colors and remain in \([\ell,L]\).

Along \(P(s)=(1-s)P+sP'\), put
\(s_i=(P_i'-P_i)/P_i(s)\),
\(M=\sum a_i s_i\), and \(S=\sum a_i s_i^2\).
The density part of MET3 gives
\[
-\sum_i A_i^*(P_i'-P_i)(R_i(P')-R_i(P))
=\int_0^1 R(P(s))
 \left[\sum_i a_i A_i^*s_i^2-M\sum_i a_iA_i^*s_i\right]ds
\ge c\int_0^1R(P(s))S\,ds\ge cD_{\rm s}.                   \tag{MET4}
\]
Here Cauchy--Schwarz gives the loss at most \(pLS\), while
\(D_{\rm s}=\int_0^1R(P(s))(S-M^2)ds\).

For the coefficient part, define
\[
h_i(x)=\min(1,x_i)(K/x_i-1).
\]
The following global ratio bound is useful:
\[
\sum_i a_i h_i(x)^2
\le C_{a_0,a_1}\min(1,K)\,\frac{D_{\rm s}}{R(P)}.           \tag{MET5}
\]
To prove it, note first that
\[
\frac{D_{\rm s}}{R(P)}
=\sum_i a_i(x_i+K/x_i)-p(1+K).                             \tag{MET6}
\]
If \(K\ge2\), then \(|h_i|\le1+K\), while weighted
arithmetic-geometric mean gives
\[
\frac{D_{\rm s}}{R(P)}
\ge p[K^{1/p}+K^{1-1/p}-1-K]\ge c_pK^2.
\]
The last inequality holds uniformly for \(K\ge2\), because
\(p<1/2\), the bracket is positive, and its ratio to \(K^2\)
has positive infimum there. If \(K\le1/2\), reverse the endpoints:
\(h_i(1/x)=-h_i(x)/K\) and the right side of MET6 is divided by
\(K\). This reduces the claim to the preceding case with the
required factor \(\min(1,K)\).

For \(1/2\le K\le2\), the \(h_i\) are bounded. Expression MET6
is coercive when any \(x_i\) tends to zero or infinity, so only a
compact subset of the positive quadrant remains. Its unique zero is
\(x_0=x_1=1\). Near that point its quadratic form is
\(\sum a_i y_i^2-(\sum a_i y_i)^2\), \(y_i=\log x_i\),
which is positive definite because \(p<1\). The numerator in
MET5 vanishes quadratically too. Compactness completes the proof.

The residual in MET3 is exactly
\(R(P)\sum_i a_i h_i(x)(A_i'-A_i)\). Cauchy--Schwarz, MET5,
and Young's inequality absorb half of MET4 and prove MET2.
No receiving/source density comparability was imposed.

### Explicit uniform constant in the ratio step

The constant in MET5 can in fact be chosen as **12 for every
\(0<p\le1/2\)**. For \(K\ge2\), the preceding lower bound is at
least \(pK^2/4\), while \(\sum a_i h_i^2\le(9/4)pK^2\).
For \(1/2\le K\le2\), one has
\[
|h_i|\le(\sqrt2+1)|\sqrt{x_i}-\sqrt K|.
\]
Weighted arithmetic-geometric mean with a constant input of weight
\(1-p\) gives, as in CTJ9,
\[
\sum_i a_i(\sqrt{x_i}-\sqrt K)^2
\le1-p+\sum_i a_ix_i-K
=D_R(P,P')/R(P)\le D_{\rm s}/R(P).
\]
Since \(\min(1,K)\ge1/2\), the required constant here is
\(2(\sqrt2+1)^2<12\). Endpoint reversal covers \(K\le1/2\).
Thus MET2 may take
\[
C=\frac{6}{\ell-pL}.                                      \tag{MET2a}
\]
This improves the abstract compactness proof but changes none of
the hypotheses or remaining current obligations.

## 2. Two oblique edges pay the vertical minimum weight

Let \(D_jw=(-\zeta_j h w,w)\), \(0<\zeta_1<\zeta_2\),
and set
\[
c_1=\frac{\zeta_2}{\zeta_2-\zeta_1},\qquad
c_2=-\frac{\zeta_1}{\zeta_2-\zeta_1}.
\]
Then \((0,w)=D_1c_1w+D_2c_2w\). For arbitrary nonnegative
\(W\) and a bounded scalar or vector label \(A\),
\[
\begin{split}
&\int\nu(dw)\int\min(W(z),W(z+(0,w)))
                  |A(z+(0,w))-A(z)|^2dz\\
&\quad\le2|c_1|^\sigma F_{D_1}(W,A)
                 +2|c_2|^\sigma F_{D_2}(W,A),
\end{split}                                                   \tag{MET7}
\]
where \(F_D(W,A)=\int W(z)|A(z+Dw)-A(z)|^2\nu(dw)dz\).

At the intermediate point use the squared triangle inequality,
weight its first edge by the initial \(W\), and its second edge by
the FINAL \(W\). Reverse the second edge when integrating and
change variables in its endpoint. Both resulting source weights are
then the ones in the displayed \(F_D\). Stable scaling supplies
\(|c_j|^\sigma\). This is the audited SE11 minimum-weight argument
specialized to TSA's two fixed slopes; it is not a new law transfer.

MET7 applies to \(W=R(P)\) and to each color label \(A_i\).
Thus the error in MET2 has no remaining intermediate-prior mismatch.
The SAME label must be used for all physical marks. For independent
\(A_{i,w}\), MET7 holds one label at a time, but summing their
separate auxiliary dissipations is precisely the unresolved
infinite-label problem.

## 3. A concave correction controls source-weighted label differences

Allow signed centered labels \(|A_i|\le M\) in this subsection.
Let
\[
C_b=M^2[p+4/(1-p)+1],\qquad
Q_b(P,N)=R(P)\left[C_b-\sum_i a_i|A_i|^2\right].             \tag{MET8}
\]
CTJ proves on the convex cone \(|N_i|\le MP_i\) that, along every
linear segment,
\[
-Q_b''\ge R\left[M^2\left(\sum_i a_i s_i^2-
                            (\sum_i a_is_i)^2\right)
                       +\sum_i a_i|A_i'|^2\right].           \tag{MET9}
\]
The prime on \(A_i\) in MET9 denotes the derivative along that
linear segment. It is not the second endpoint notation of Section 1.

Let \(D_{Q_b}(X,X')=Q_b(X)+DQ_b(X)(X'-X)-Q_b(X')\),
where \(X=(P,N)\). There is \(c_b>0\), depending only on the
fixed exponents, such that
\[
D_{Q_b}(X,X')\ge c_b R(P)\sum_i a_i|A_i^{\rm end}-A_i|^2.
                                                                    \tag{MET10}
\]
For completeness, if every density ratio lies in \([1/2,2]\),
then along the segment
\(R(P(s))\ge2^{-p}R(P)\) and
\[
\frac{dA_i(s)}{ds}
=\frac{x_i}{(1-s+sx_i)^2}(A_i^{\rm end}-A_i),
\]
whose scalar prefactor is at least \(1/8\). Integrating MET9
against \(1-s\) proves MET10 in this case.

Outside that ratio box the strictly positive monomial concavity gap
\[
D_R(P,P')/R(P)=1-p+\sum_i a_ix_i-K
\]
has a positive infimum. Coercivity at infinity follows because its
linear term dominates a degree-\(p\) monomial; at a finite boundary
where one ratio tends to zero its value remains positive. The unique
zero is the vector of ones. Thus the \(M^2D_R\) part of MET9 pays
the bounded quantity \(\sum a_i|\Delta A_i|^2\le4pM^2\).
This proves MET10 globally, without a receiving-prior comparison.

For \(C\ge C_b\), put \(Q_C=CR-V\),
\(V=R\sum_i a_i|A_i|^2\). Then
\[
D_{Q_C}\ge(C-C_b)D_R
                    +c_b R(P)\sum_i a_i|\Delta A_i|^2.       \tag{MET11}
\]
Under any common symmetric translation generator \(\mathcal A\)
acting on all \(P_i,N_i\), integration of its exact Jensen gap gives
\[
\partial_h\int Q_C
\ge(C-C_b)\partial_h\int R
                   +c_b\sum_i a_i F_{\mathcal A}(R,A_i).     \tag{MET12}
\]
This is an unweighted integrated identity, whenever all terms are
legal, for example on a finite periodic domain or with explicitly
verified full-space integrability. An output weight has its full
generator correction and is not silently inserted into MET12.

## 4. The exact corrected-functional constant

Here is the formal current reduction with every coefficient kept.
Suppose the SAME observation gives the physical overlap bound
\[
\partial_t E\ge m_*\partial_h E-K_0 F_{\mathcal A}(R,A)
                       +\text{other retained terms},        \tag{MET13}
\]
where \(E=\int R\), \(\partial_hE\) is the fixed-physical-time
common auxiliary derivative, and the coefficient energy already
includes the color weights \(a_i\). In the factorized TSA setting,
MET2 supplies the vertical pair bound, MET7 supplies the minimum
path comparison, and the common physical generator supplies
\(m_*\) by actual Lévy-measure domination. Favorable vertical
entropy can be retained in the other terms.

With \(K=K_0/c_b\), substitution of MET12 gives
\[
\partial_h\Big([m_*+K(C-C_b)]E-K\int Q_C\Big)
\le\partial_t E+\text{the corresponding retained terms}.     \tag{MET14}
\]
The quantity in parentheses is exactly
\[
\boxed{S=(m_*-KC_b)E+K\int V.}                              \tag{MET15}
\]
Increasing the concavity constant \(C\) cancels out of this
functional. Thus \(m_*>KC_b\) is one sufficient positivity gate;
a sharper lower bound on \(\int V/E\) may relax it. If the gate
holds, \(S\) is positive and comparable with \(E\), and a valid
fine face for \(E\) also gives one for \(S\). Physical-time
derivatives of the coefficient labels were never introduced.

The estimates above do not verify this gate for arbitrary contrast.
In particular \(C_b\) is of order \(M^2\), not \(pM^2\), for
small \(p\), even though \(V\le pM^2R\). Centering a scalar
coefficient reduces \(M\) to its half-contrast, but does not make
that contrast structurally small in the unrestricted task. The
remaining issue is a sharper SAME-current signed estimate, not the
already repaired shifted intermediate prior.

## 5. Historical and target scope

RF already proves the target-shaped classical Hölder estimate under
the extra representation bound
\(k(z,r\theta)=\sum_jb_j(r,\theta)a_j(z,\theta)\),
\(\sum_j\|b_j\|_\infty\|a_j\|_\infty<\infty\). The scalar
factorized coefficient is a one-term example. This note does not
claim that class as a new theorem. Its new algebraic contribution
is MET2/MET5 and the use of CTJ's full concavity gap to obtain the
source-weighted MET10, followed by the exact constant cancellation
MET15.

For unrestricted radius-dependent coefficients, each physical mark
has a different label. RF/AE4's finite-budget telescope and MET7
cannot turn their independent diagonal energies into one bounded
potential. PMN further shows that a probability normalization of
those labels retains a genuine moving-measure action.

The weighted full-space limits, complete kinetic current, actual
native fine/coarse faces, and arbitrary-contrast constant gate must
all be checked before turning MET14 into a target claim. None is
asserted here.

### Exact sources read

- CTJ, `covariance_transport_and_linear_label_jensen_gap.md`,
  `fc1c2b70cc772bb32d4d8de868738af9bc837bd2`.
- TSA v2, `two_slope_stable_auxiliary_flow_and_energy_interface.md`,
  `8fb435cafe4fab800edaa3892540d08d269b0fa7`.
- `research/legacy-root/notes/undated/scalar_entropy.md`,
  `b38f928464bd6784d3904bd2f47507a0cd29cb7c`, SE10--12; audit
  `scalar_audit.md`, `95f956170395bc256ae1b9e1e54cdbbb662a7bf3`.
- `research/legacy-root/notes/undated/angular_entropy.md`,
  `afbb41377b07fb255b50a9f6ea2f25b41e82cfcc`, AE4.
- `research/legacy-root/notes/undated/radial_factorization.md`,
  `2976bbe198b02b44ac166bae5c9d8d3e36d5a2d3`; matching RF audit
  `63e4d778887ad6a6c91806b376fbbd8b32feae52` covers the stated
  frozen pre-ledger proof version.

The restricted theorem is historical evidence; this note's auxiliary
inequalities have been derived directly above. The unrestricted
target remains unresolved.
