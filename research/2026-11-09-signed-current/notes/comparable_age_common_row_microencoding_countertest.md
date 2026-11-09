# Comparable-age microencoding in one common full kinetic row

Date: 2026-11-09 UTC. Author: native_regularization.
Abbreviation: **CAM**.
Status: **proved initial-cohort countertest; independent audit requested**.

**Scope first.** This is an initial product cohort, with its birth time
known. It is not the genuine fixed-width first-product-source family
in FAS/DCA, and no vanishing fixed-horizon native budget is supplied.
It therefore does not refute their remaining native-source estimate or the target.
It shows that a generic bound of the complete same-prior current by
a fixed constant times risk cannot be justified at comparable actual
and copy ages merely from a smooth product receiver. The complete
current, including its negative square, has a positive integral of
order one on a copy interval of length of order the actual age.

The construction retains the actual spatial flight, one common
increment-even row, the fixed observation Student, all receiving
tails, and the true event of leaving the region where the two
periodic calculations apply. No derivative is transferred through
a small total-variation error.

## 1. Fixed parameters and one actual common row

It suffices to take \(d=1,\sigma=1\). Let
\[
c_1=\int_{\mathbb R}(1-\cos w)|w|^{-2}dw,\qquad
h_\epsilon=\epsilon/c_1.
\]
Choose \(m=1\), \(A_0=1/4\), and eventually a sufficiently small
fixed \(0<\delta<1/4\). Thus the physical rows below all lie in
the fixed interval \([1/2,3/2]\).

Fix \(a>0\), set \(A_0^{\rm tag}=-a\), \(A_1^{\rm tag}=a\), and
let \(\chi\) be smooth, equal to zero on a fixed neighborhood of
\(-a\), equal to one on a fixed neighborhood of \(a\), and taking
values in \([0,1]\). Define the single physical row
\[
q_\epsilon(t,x,v,w)
=m+\delta\,
 \chi\!\left(\frac{x-tv}{h_\epsilon}\right)\cos(v/\epsilon).
\tag{CAM1}
\]
It is independent of \(w\), hence increment-even, and is smooth
for each fixed \(\epsilon>0\). The actual generator is the full
stable generator with this row; no jump channel is removed.

The initial immutable bit has probabilities \(1/2,1/2\). Conditional
on \(I=i\), let
\[
X_0=h_\epsilon A_i^{\rm tag},\qquad V_0\sim r_\ell,
\tag{CAM2}
\]
where \(r_\ell\) is a fixed strictly positive smooth Student density
with sufficiently many finite moments. Its scale is independent of
\(\epsilon\). The same is true of the independent observation
Student \(r_H\).

Existence of this particular smooth scalar-rate law can also be
seen directly by a stable time change. In operational time, keep a
fixed stable path \(L_u\), and solve
\[
t'(u)=q_\epsilon(t(u),x(u),V_0+L_u)^{-1},\qquad
x'(u)=(V_0+L_u)\,q_\epsilon(t(u),x(u),V_0+L_u)^{-1}.
\]
On each bounded operational interval the cadlag stable path is
bounded, and these equations have the usual Caratheodory solution.
The first coordinate is strictly increasing with bounded positive
derivative. Inverting it gives \(X'=V\) and precisely the scalar
stable rate CAM1. This also provides the common-path comparison
used below.

Fix a dimensionless total horizon \(\mathsf L>0\). All physical
times in the test lie in \([0,\mathsf Lh_\epsilon]\). The law can
be continued with its same full row beyond this interval.

## 2. The spatial selector is genuinely constant with high probability

For an actual path,
\[
\frac{X_t-tV_t}{h_\epsilon}
=A_I^{\rm tag}-\frac1{h_\epsilon}\int_0^t r\,dV_r.
\tag{CAM3}
\]
The initial velocity cancels exactly, even if it is large. The
upper stable row and the zero symmetric drift imply, for every
fixed selector-neighborhood radius \(b_*>0\),
\[
P\left(
 \sup_{t\le\mathsf Lh_\epsilon}
 \left|h_\epsilon^{-1}\int_0^t r\,dV_r\right|>b_*
 \right)
\le C_{\mathsf L,\Lambda,b_*}\,h_\epsilon.
\tag{CAM4}
\]
For a direct proof split the weighted jumps at size \(b_*\).
Their large-jump compensator is bounded by
\(C b_*^{-1}\int_0^{\mathsf Lh_\epsilon}(r/h_\epsilon)\,dr
=O(h_\epsilon)\). The stopped centered small-jump martingale has
quadratic variation at most \(C b_*h_\epsilon\), and Doob's
inequality pays the same bound. Evenness removes the truncation
drift. No first velocity moment is used.

Consequently the common row agrees, up to an event of probability
\(O(h_\epsilon)\), with the separated calculations
\[
q_0=m,\qquad q_1(v)=m+\delta\cos(v/\epsilon)
\tag{CAM5}
\]
on the two initial cohorts. The time-change construction couples
the paths up to the true selector exit. Observation by an independent
common kernel preserves this total-variation comparison. Binary
risk is Lipschitz for finite tagged total variation. We shall
transfer endpoint risks, not their derivatives.

## 3. The exact cancellation coordinate retains spatial flight

Take actual time \(t=sh_\epsilon\), copy age
\(\tau=\rho h_\epsilon\), where \(s,\rho>0\). Use the genuine
TFV observation
\[
O=Z_t+N_\tau+D_{-\tau}W,\qquad W\sim r_H,
\]
with copy amplitude \(A_0\). Write \(L=s+\rho\) in this section.

For the separated row of color \(i\), write
\[
V_{sh_\epsilon}=V_0+\epsilon U_s,\qquad
X_{sh_\epsilon}
=h_\epsilon A_i^{\rm tag}
 +h_\epsilon sV_0+h_\epsilon\epsilon\int_0^sU_r\,dr .
\tag{CAM6}
\]
The microscopic velocity has generator
\((m+\delta_i\cos\theta)\mathcal A\), where
\(\mathcal A e^{ik\theta}=-|k|e^{ik\theta}\),
\(\delta_0=0,\delta_1=\delta\), and its initial phase is
\(\theta_0=V_0/\epsilon\bmod2\pi\).

The projected observed coordinate is exactly
\[
Y_i=\frac{O_x/h_\epsilon+\rho O_v-A_i^{\rm tag}}{L}
=V_0+\epsilon
 \frac{\int_0^sU_r\,dr+\rho U_s+G_\rho^x+\rho G_\rho^v}{L}.
\tag{CAM7}
\]
Here \((G_\rho^x,G_\rho^v)\) is the normalized reflected stable
copy. In particular the coefficient of an actual microscopic
jump at time \(r\) is
\[
a(r)=1-r/L,
\]
and the independent projected copy has Cauchy characteristic
exponent
\[
A_0J_{\rm cp},\qquad J_{\rm cp}=\frac{\rho^2}{2L}.
\tag{CAM8}
\]
Replacing the actual spatial path by its final velocity would
give a different projection and is not used.

## 4. A rigorous first-order periodic response

Temporarily make the initial microscopic phase uniform on the
circle. Let \(f_{s,\rho,\delta}\) be the density, relative to uniform
circle measure, of \(Y_1/\epsilon\bmod2\pi\) after the projection
in CAM7. It is smooth and has mean one because the independent
copy in CAM8 has positive Cauchy time.

The exact first-order formula is
\[
f_{s,\rho,\delta}(\theta)
=1-\delta D(s,\rho)\cos\theta+O(\delta^2),
\tag{CAM9}
\]
uniformly with any fixed finite number of circle derivatives
on compact positive \(\rho\) and bounded \(s\) intervals, where
\[
D(s,\rho)=
e^{-A_0\rho^2/(2L)}
\int_0^s\left(1-\frac rL\right)
\exp\left[
-\frac{m\{r^2+(L-r)^2-\rho^2\}}{2L}
\right]\,dr .
\tag{CAM10}
\]
In particular \(D(s,\rho)>0\) for \(s>0\).

Here is a bounded probabilistic/Fourier justification of the
perturbation, rather than a formal differentiation of a rough
semigroup. Before the independent copy, put
\[
F_n(r)=E\exp\left\{i\left[
\theta_0+\int_0^r a(l)\,dU_l+n\theta_r\right]\right\}.
\]
The generator gives the exact hierarchy
\[
F_n'=-|a(r)+n|
 \left[mF_n+\frac{\delta}{2}(F_{n-1}+F_{n+1})\right],
\qquad F_n(0)=1_{\{n=-1\}}.
\tag{CAM11}
\]
Conjugating by the alternating signs makes the off-diagonal
coefficients nonnegative. The resulting evolution is that of a
nearest-neighbor chain with jump rates
\((|\delta|/2)|a+n|\), killed at rate
\((m-|\delta|)|a+n|\). Its rates grow at most linearly in
\(|n|\), so a quadratic Lyapunov function gives nonexplosion.
It is a positive contraction evolution. Duhamel's one-edge term
for \(F_0\) is
\[
-\frac{\delta}{2}\int_0^s
 a(r)e^{-m\int_r^s a(l)dl}
       e^{-m\int_0^r(1-a(l))dl}\,dr .
\]
Multiplication by the copy factor gives CAM9--10. Histories
with two or more off-diagonal transitions bound the remaining
terms by \(O(\delta^2)\) on a bounded horizon. For a fixed higher
Fourier mode the same argument applies; the independent copy
contributes \(e^{-A_0J_{\rm cp}|k|}\), summably controlling every
fixed Fourier derivative. This proves the claimed response and
its uniformity. No likelihood change between two infinite
physical jump intensities is invoked.

For later comparison, the observed color-one coefficient has
first-order form
\[
E[q_1(V_t)\mid\hbox{observed cell phase}=\theta]
=m+\delta B(s,\rho)\cos\theta+O(\delta^2),
\tag{CAM12}
\]
\[
B(s,\rho)=
\exp\left[-\frac{ms^2+A_0\rho^2}{2L}\right]>0 .
\]
Indeed its new Fourier coefficient at first order is
\(E_0[e^{iY/\epsilon}\cos\theta_s]\); the initial phase cancels
one of the two harmonics, leaving the factor in CAM12.
The part \(m f\) is divided by the same observed density,
so the formula is for the conditional coefficient, not for an
un-normalized flux.

## 5. From periodic cells to the smooth product receiver

For actual \(V_0\sim r_\ell\), the limiting observed density has a
slow product factor and the fast cell factor in CAM9. This is a
two-scale density statement, not weak convergence of observations
followed by an unjustified continuity claim for risk.

For completeness, decompose the initial velocity into cells
\(V_0=\epsilon(2\pi n+\theta_0)\). In the transformed coordinates
\((Y_i,W_i')\), where \(W_i'=O_v-Y_i\), the microscopic law produces
shifts \(\epsilon C,\epsilon E\) of the initial factors
\(r_\ell(Y_i-\epsilon C)r_H(W_i'-\epsilon E)\).
After periodizing in \(C\), its circle density is precisely
\(f_{s,\rho,\delta}\).
On bounded microscopic shifts and bounded slow coordinates, the
smooth initial factors converge uniformly to their unshifted
values. The remaining shifts are controlled by any fixed
sub-Cauchy moment, uniformly over initial cell phase and bounded
microscopic horizons, using the actual upper row and the copy.
The slow tails are controlled by probability mass. First truncate,
then use the ordinary cell Riemann sums, and finally remove the
truncations. This proves strong two-scale \(L^1\) convergence.
The binary perspective is homogeneous and Lipschitz on the
nonnegative quadrant, so the same statement gives convergence of
the risk integrals used below.

This argument requires neither a density nor a regular transition
map for the unchanged original law. The only independent smoothing
density used for the cell output is the genuine additive copy.

## 6. Strict risk gain on the complete CAR diagonal

Now keep \(L=\mathsf L\) fixed and let \(s=\mathsf L-\rho\).
Use the coordinates of color one,
\[
y=\frac{O_x/h_\epsilon+\rho O_v-A_1^{\rm tag}}{\mathsf L},
\qquad w=O_v-y,\qquad
\Delta A=A_1^{\rm tag}-A_0^{\rm tag}.
\]
The slow colored densities, including their masses, are
\[
p_1(y,w)=\tfrac12 r_\ell(y)r_H(w),\qquad
p_0(y,w)=\tfrac12
 r_\ell(y+\Delta A/\mathsf L)
 r_H(w-\Delta A/\mathsf L).
\tag{CAM13}
\]
They are independent of \(\rho\). This is the exact macroscopic
cancellation: the determinant-one changes after the common
determinant \(\mathsf L\) only shear the observation. The entire
spatial flight \(sV_0\) has been retained.

Put \(\Phi(p_0,p_1)=p_0p_1/(p_0+p_1)\). For the separated rows,
and therefore for the common row by CAM4, the copied risk tends to
\[
\mathcal R(s,\rho)=
\int_{\mathbb R^2}\frac1{2\pi}\int_0^{2\pi}
 \Phi\big(p_0(y,w),p_1(y,w)f_{s,\rho,\delta}(\theta)\big)
 \,d\theta\,dy\,dw .
\tag{CAM14}
\]
At the coarse endpoint \(s=0,\rho=\mathsf L\), the cell density
is identically one, so
\[
\mathcal R(0,\mathsf L)=\int\Phi(p_0,p_1).
\]
At every fixed interior \(s_*>0,\rho_*>0\) with sum \(\mathsf L\),
CAM9 makes \(f\) nonconstant for sufficiently small fixed nonzero
\(\delta\). Since both Students are strictly positive, strict
concavity in the second argument gives the STRICT gap
\[
\Delta_*=
\mathcal R(0,\mathsf L)-\mathcal R(s_*,\rho_*)>0 .
\tag{CAM15}
\]
The first useful quantitative term is
\[
\Delta_*=
\frac{\delta^2D(s_*,\rho_*)^2}{2}
\int\frac{p_0^2p_1^2}{(p_0+p_1)^3}\,dy\,dw
+O(\delta^3).
\tag{CAM16}
\]
The integral is finite and strictly positive. The Taylor remainder
is bounded by a fixed constant times the total mass because the
cell density stays in a fixed positive interval for small delta.
No enlargement of the fixed receiver or observation scales is
required.

Let \(r_\epsilon(t,\tau)\) denote risk under the ACTUAL common row.
CAM4 and the two-scale limit prove
\[
r_\epsilon(0,\mathsf Lh_\epsilon)
-r_\epsilon(s_*h_\epsilon,\rho_*h_\epsilon)
\longrightarrow\Delta_*>0 .
\tag{CAM17}
\]

## 7. The complete current, not a discarded remainder

The exact same-prior reflected-copy identity along
\(t=\mathsf Lh_\epsilon-\tau\) is
\[
\frac{d}{d\tau}r_\epsilon(t,\tau)
=\mathcal T_\epsilon(t,\tau),
\]
\[
\mathcal T_\epsilon
=\int P(do)\int
 \left[2\operatorname{Cov}(I,q_\epsilon\mid O=o)\Delta_wu(o)
       -(\bar q_\epsilon(o,w)-A_0)(\Delta_wu(o))^2\right]\nu(dw).
\tag{CAM18}
\]
This is the FULL row and its full retained negative square.
There is no separate mark removed in writing CAM18.
At every positive floor the even paired linear term and the
quadratic term are legal. The ASC signed-kernel/kinetic chain
argument applies equally to an actual probability cohort with
no source term; it avoids a false Cauchy first-moment assumption.

Integrating CAM18, then using CAM17, gives
\[
\int_{\rho_*h_\epsilon}^{\mathsf Lh_\epsilon}
 \mathcal T_\epsilon(\mathsf Lh_\epsilon-\tau,\tau)\,d\tau
\longrightarrow\Delta_*>0 .
\tag{CAM19}
\]
In contrast,
\[
\int_{\rho_*h_\epsilon}^{\mathsf Lh_\epsilon}
 r_\epsilon(\mathsf Lh_\epsilon-\tau,\tau)\,d\tau
\le(\mathsf L-\rho_*)h_\epsilon/4\longrightarrow0.
\tag{CAM20}
\]
Thus a generic structural estimate
\(\mathcal T_\epsilon\le C r_\epsilon\) cannot hold on all such
initial product cohorts with \(C\) independent of epsilon.
The average complete current is of order \(1/h_\epsilon\).
Its positivity alone would not establish this obstruction;
the explicit scale comparison CAM19--20 is essential.

The proof passes the TWO TRUE risk faces through the common-row
coupling. It never assumes convergence of a differentiated density
under a total-variation error. There is no phase exit kill or
unrecorded cap. The genuine process is continued on the exceptional
selector-exit event, which is paid in CAM4.

A complementary frozen-current check is available from CAM9 and
CAM12. On the rescaled marks \(w=\epsilon z\), the cell shift is
\(\rho z/(s+\rho)\). Phase-averaging the full paired current has
leading coefficient
\[
\delta^2 U^2 D(s,\rho)
 \big[B(s,\rho)-(m-A_0)D(s,\rho)\big]
       \big(1-\cos(\rho z/(s+\rho))\big).
\tag{CAM21}
\]
Here \(U\) is the slow posterior variance and the slow density
factor is understood. The bracket is positive for sufficiently
small fixed \(s>0\), since \(D/B=s+o(s)\). Thus the retained
negative square does not force a cancellation analogous to the
particular PSCOMP family. The robust full-current conclusion is
CAM19; CAM21 is its local perturbative calibration.

For a deterministic initial birth in a gamma-two resolvent, the
gamma-two time-fiber prior is \(s\) times the exponential prior,
so their posteriors coincide. Its first two gamma collision terms
are the same expression with that positive \(s\) factor. This is
only a statement about those collision terms. A complete
mean-age derivative has its additional age/transport terms and
is not identified with CAM18.

## 8. Exact limitation and next live-source question

This family has smooth product receiving velocities, a common
full bounded even row, and true kinetic motion. Nevertheless the
birth measure is an INITIAL product cohort. It does not have the
fixed-width, time-regular first-source structure in FAS/DCA.
On the SHRINKING tested horizon, CAM3--4 do give ordinary physical
posterior risk O(h_epsilon), since the focal coordinate identifies
the initial tag outside its paid exit event. But after the fixed
vertical Student observation the fine risk need not tend to zero.
This is consistent with DCA: taking L_0 of order h_epsilon makes
its D/(L_0 f_H) bound order one. No vanishing original FIXED-HORIZON
native budget, or fixed-positive-age native fine bound, is supplied.
Those distinctions are material.

Therefore CAM excludes a generic comparable-age current/risk
bound based only on product receiving velocity. It does NOT
exclude a bound using the genuine first-source time identity,
the all-cohort physical source energy, or the native small-risk
premise. In particular CAM is not a classical counterexample to
the repository's uniform Holder target.

The next executable question is whether DCA's count-free source
energy and retained birth-time dependence pay precisely this
microencoding mechanism when initial cohorts are replaced by
the one actual genuine first-source family.

Exact supporting conventions:

- TFV: transported_fixed_velocity_observation_and_native_fine_face.md,
  68c81526cb857e6d7cbc8a123e24260e9ea595f0.
- ASC: all_order_signed_copy_commutator_and_gamma_two_entropy.md,
  3507c1c689110942907dffb21754f356616a8fe1.
- GTR: gamma_two_resolvent_full_current_and_transport_remainder.md,
  ebacd3ea016f40c164bdae0aeab26e90531c616d.
- PSCOMP: periodic_source_complete_current_and_scale_cancellation.md,
  e68f74725755d1543aa68749abccdf607c4d6816.

The parent proposed the comparable-age cancellation-coordinate test
and requested the periodic common-row challenge. CAM is the
specific calculation, not a claim that all such mechanisms are new
relative to the repository's earlier frozen-current obstructions.

