# One affine spacetime phase: the occupation theorem in every dimension

Version APOD1, 2026-10-24. **Complete auxiliary candidate, author
reconstructed; independent whole review requested.** This is a separate
extension of the frozen d=1 proof `affine_phase_occupation.md`,
`71593f11664fcca8abe8ee32dc977b33d26ca108`. That complete source has
two whole reviews and a scoped Fourier review. Its bytes are unchanged.
The author first proposed a local affine extension of the transformed
transport map; theorem-interface independently supplied the simpler
global triangular extension used here. Root coordinates the separate
PDE consequence. No unrestricted-kernel theorem is claimed.

The additional dependency is the audited all-dimensional velocity
coupling FC5 in `focusing_coupling_probe.md`, frozen
`d23a8fa861a6001693c303b3f300c2a46d23c454`. Its common-additive-baseline
and maximum/meeting estimates are exactly those used in SHF2. All
other probabilistic estimates below are proved explicitly or are the
dimension-independent arguments of APO1–APO6 with their replacements
specified here.

## APOD1 — Exact all-dimensional statement

Fix d>=1, 0<sigma<2 and 0<lambda<=Lambda. Let the Borel increment
coefficient have one affine spacetime phase:

\[
 k(t,x,v,w)=A(a t+b\cdot x,v,w),
 \quad a\in\mathbb R,\ b\in\mathbb R^d,
 \quad a^2+|b|^2=1,
 \quad \lambda\le A\le\Lambda,
 \quad A(y,v,w)=A(y,v,-w).
 \tag{APOD1.1}
\]

Use `nu_d(dw)=|w|^(-d-sigma)dw`. Fix a bounded comparison region in
time and phase space, elapsed horizons at most one, and a bound R
for |v| before its exit. For each logarithmic offset u in [0,1), set
`ell(v)=a+b dot v` and, when ell(v)!=0,

\[
 n(v)=\lfloor\log_2|\ell(v)|-u\rfloor,
 \qquad a_0(v)=\lambda |\ell(v)|/2^{n(v)+u+1}.
 \tag{APOD1.2}
\]

Set a0=lambda/2 when ell=0. Then lambda/2<=a0<=lambda. Define the
SAME cutoff family for all receiving sets and tolerances by

\[
 k_\delta=a_0(v)\quad(|w|<\delta),
 \qquad k_\delta=k\quad(|w|\ge\delta).
 \tag{APOD1.3}
\]

There is a modulus omega(m)->0, depending only on d,sigma,lambda,
Lambda and the comparison geometry, such that the actual laws of
APOD1.3 satisfy

\[
 \mathbb E\int_0^{T\wedge\tau_D}
              1_E(t_0+s,X_s)ds\le\omega(|E|)
 \tag{APOD1.4}
\]

for every Borel time-position set E, uniformly over all starting
states in the comparison region, theta=(a,b), offset u, delta>0,
and A. For every fixed delta their stopped joint spacetime
occupation is absolutely continuous with respect to `dt dx dv`.
The custom kernels have the fixed structural bounds lambda/2,Lambda;
no degenerating lower bound is introduced. The coefficient in the
original PDE remains k and is recovered in classical comparison as
delta decreases to zero.

## APOD2 — Nonlinear transport Fourier lemma in R^d

Replace the scalar monotone bi-Lipschitz function b in APO1 by a
global bi-Lipschitz homeomorphism F:R^d->R^d with constants m,M:

\[
 m|v-v'|\le|F(v)-F(v')|\le M|v-v'|.
\]

Let the velocity coefficient be arbitrary Borel in the deterministic
clock time and v,w, even and between ell,L, and equal to one common
constant c in [ell,L] below delta. The all-dimensional analogue of
APO1 is

\[
 \left\|\mathbb E_v
   \left[e^{i\xi\cdot\int_s^tF(V_q)dq}f(V_t)\right]
                                      \right\|_\infty
 \le C e^{-c_1(t-s)|\xi|^{\sigma/(1+\sigma)}}\|f\|_\infty.
 \tag{APOD2.1}
\]

Here the norm on f is for arbitrary bounded Borel complex functions.
Constants depend only on d,sigma,ell,L,m,M.

For completeness, all changes to APO1's proof are as follows. In Fourier
direction e, define

\[
 v_\pm=F^{-1}(F(v_0)\pm\pi e),
 \qquad A_\pm=v_\pm-v_0.
\]

The amplitudes lie in the fixed annulus
`pi/M<=|A_pm|<=pi/m`. Jumps A_pm and -A_pm at times 1/4 and 3/4
return to v0 and give integrated-vector displacement
`integral_0^1[F(V_q)-F(v0)]dq=+-pi e/2` exactly. Uniform small mark
balls and time windows therefore give the same two steering events;
the conditioned small-noise bound is now the vector martingale bound
`E sup|M|^2<=C_d Lambda r0^(2-sigma)`. All-dimensional FC5 supplies
the meeting estimate and the Euclidean difference-maximum estimate.
The future phase error is at most M times the time integral of that
difference. Thus equal-mass sublaw pairing cancels every bounded
complex terminal f just as in APO1. Finally

\[
 F_r(z)=\frac{F(v_0+rz)-F(v_0)}r
\]

is again a global bi-Lipschitz homeomorphism with the SAME constants.
Scaling and semigroup iteration prove APOD2.1 at every frequency.
No derivative of F, moment of V, or smallness of coefficient contrast
is needed.

Fourier inversion gives a bounded density for the accumulated vector
Z with

\[
 \|\rho_{Z_t}\|_\infty\le C(t-s)^{-Q_d},
 \qquad Q_d=d(1+\sigma)/\sigma.
 \tag{APOD2.2}
\]

For fixed delta, the pair (Z_t,V_t) has a joint density in R^(2d).
Indeed the last-proposed-jump argument gives an absolutely continuous
velocity marginal, since the additive reference contains a full
ell-stable summand in R^d. Disintegrating against that marginal gives
a jointly measurable Fourier density q(xi,v), whose L1(v) norm is
the total variation of the velocity-valued Fourier measure.
APOD2.1 makes it integrable over R^d_xi. Fubini and Fourier inversion,
or Gaussian convolution followed by dominated inversion, give the
joint density exactly as in APO1. Killing on any earlier exit only
takes a submeasure of this full endpoint law.

## APOD3 — A global triangular extension of the rotated drift

If b=0, the kernel and its constant small-jump modification are
independent of x. SHF already gives APOD1.4 and joint occupation
absolute continuity. Suppose b!=0. Rotate x,v,w orthogonally so
`b=B e1`, B=|b|>0. This preserves nu_d, the bounds and increment
evenness. In the time-x1 plane set

\[
 y=at+B x_1,\quad z_1=-Bt+a x_1,
 \qquad z_j=x_j\ (2\le j\le d).
 \tag{APOD3.1}
\]

This whole spacetime change has Jacobian one. On a geometric band
J in the v1-coordinate, write `ell=a+Bv1`, epsilon=sign ell, and
`d_J<=|ell|<=D_J`, with d_J>0. The increasing clock is
`q=epsilon(y-y_start)`. Before leaving J and the comparison region,
the exact transported vector has drift

\[
 F_1(v)=\frac{-B+av_1}{|a+Bv_1|},
 \qquad
 F_j(v)=\frac{v_j}{|a+Bv_1|}\ (2\le j\le d).
 \tag{APOD3.2}
\]

The velocity jump coefficient is `k_delta/|ell|`, independent of z.
Its full additive baseline is the constant c_J=a0/|ell| on this
band, with a finite nonnegative remainder above delta. Bounds depend
only on lambda,Lambda,d_J,D_J.

Here is a global bi-Lipschitz extension of F from
`J times [-R,R]^(d-1)`. Extend F1 by its affine tangent at each
endpoint of J. Its derivative keeps one sign and satisfies

\[
 D_J^{-2}\le |F_1'|\le d_J^{-2}.
\]

Extend `q_0(v1)=1/|a+Bv1|` constantly beyond both endpoints of J.
Then

\[
 D_J^{-1}\le q_0\le d_J^{-1},
 \qquad \operatorname{Lip}q_0\le B d_J^{-2}.
\]

Choose a smooth bounded nondecreasing function chi, equal to the
identity on [-R,R], with `0<=chi'<=1` and `||chi||infinity<=R+2`.
For j>=2 define globally

\[
 \widetilde F_j(v)=v_j+(q_0(v_1)-1)\chi(v_j),
 \qquad \widetilde F_1(v)=F_1(v_1).
 \tag{APOD3.3}
\]

This equals the exact drift APOD3.2 on the stated set. For fixed v1
its jth component is onto R and has scalar derivative at least
`m2=min(1,D_J^(-1))>0` and at most `max(1,d_J^(-1))`. The cross
dependence on v1 has Lipschitz constant at most
`Lq||chi||infinity`, where `Lq=B d_J^(-2)`. To verify the global
inverse bound, for two images z,z' first use

\[
 |v_1-v'_1|\le D_J^2|z_1-z'_1|.
\]

Then for every j>=2,

\[
 m_2|v_j-v'_j|
 \le |z_j-z'_j|+L_q\|\chi\|_\infty|v_1-v'_1|.
 \tag{APOD3.4}
\]

The direct Lipschitz bound follows from the same component estimates.
Surjectivity follows by solving uniquely first for v1, then for each
vj in its increasing onto scalar map. Thus F_tilde is a global
bi-Lipschitz homeomorphism, with constants depending only on
d,R,d_J,D_J. No cutoff in the v1-coordinate or bounded band length
is needed, even when B is small and the band is very wide.

Extend the velocity coefficient outside the v1-band by c_J at every
increment, retaining c_J below delta. Apply APOD2 to this extended
velocity evolution and F_tilde. The actual law until BOTH the band
exit and the original comparison exit agrees with this evolution
and transported vector. In particular the restriction |v_j|<=R
before the comparison exit is needed: the extended drift need not
match the original outside it. Endpoint killing by both exits is a
submeasure of the full extended law, which is all the density argument
requires.

The exact law identification is the same elementary clock identity
as APO3: in the original operational construction
`dq_band/dq_oper=|ell|/a0=1/c_J` until band exit. Thus the band clock
is a deterministic linear rescaling of the existing additive stable
driver and finite proposals. There is no appeal to uniqueness for an
unconstructed rough martingale problem. Finally
`dt=dq/|ell(V)|`, and the spacetime Jacobian remains one.

## APOD4 — Occupation, null sets and comparison in all dimensions

The actual construction APO2 carries over verbatim with an additive
R^d-valued stable process and nu_d proposals. Its positive physical
clock remains bounded above and below, and its source comparison
domain is the same locally C1-time/space, C2-velocity classical domain.

The uniform modulus proof APO4–APO5 also carries over, with the
following explicit substitutions. Count entrances by V1 into trimmed
inner intervals of its geometric bands. A completed entrance-to-exit
interval without a jump of full magnitude greater than eta/4 has
V1 displacement at least eta, supplied by the first component of the
small-jump martingale. Its expected squared bracket is at most
`C_d Lambda T eta^(2-sigma)`. The same disjoint-interval isometry
therefore gives `E N<=C(1+T eta^(-sigma))`. Perpendicular velocity
motion is retained; it is not conditioned away.

The scalar slab estimate for V1 follows by projecting the even
d-dimensional kernel, with fixed structural lower lambda/2 and upper
Lambda. If `|a+Bv1|<r` meets |v|<=R and 0<r<=1/4, then
`B>=3/[4(R+1)]`. Therefore the expected time in this resonance strip
is at most `C r^kappa` uniformly in theta. Away from it, only
`N_r<=C(1+|log r|)` dyadic bands meet the stopped velocity region,
and their full denominator range lies in `[r/2,2(1+R)]`.
Removing velocity-coordinate layers of width eta at their endpoints
costs at most `C N_r eta^kappa`. Each remaining inner interval has
a buffer eta; the relevant band widths are bounded below by r/2.

On every excursion APOD3 and APOD2 give a density in the entire
transverse vector z with constant depending only on r and structural
parameters. Discarding the first h units of increasing y-clock costs
at most `2h/r` per excursion. The rest is bounded by the rotated
Lebesgue volume of E times `C_r h^(-Q_d)`, and physical time has
weight at most 2/r. Conditional restart at the actual entrance and
the excursion count thus give

\[
 \mathbb E\int_0^{T\wedge\tau_D}1_E(t_0+s,X_s)ds
 \le C r^\kappa+C N_r\eta^\kappa
                 +C_{r,\eta}[h+h^{-Q_d}|E|].
 \tag{APOD4.1}
\]

All constants are uniform in theta, u, delta and A. As in APO5,
choose r, eta, h and then |E| in that order. Only the accounting
changes; a0 and the actual law were fixed in APOD1.2. This proves
a genuine uniform modulus for that same family. The case B=0 was
already covered by ordinary SHF.

For qualitative joint occupation absolute continuity, each band
provides a joint density in (z,V) at each positive band-clock time
by APOD2–APOD3. Countable inner-interval excursions cover all occupied
times except the countably many hyperplanes V1=band endpoint and
ell=0, which have zero time by the scalar slab estimate. Integrating
these joint endpoint laws in the band clock and using the Jacobian-one
spacetime rotation proves `occupation << dt dx dv`. No uniform joint
density bound is asserted. For B=0 use the ordinary additive-reference
last-proposed-jump argument in physical time.

Evenness and the unchanged large-increment coefficient give the exact
classical approximation error

\[
 |L_{k_\delta}G-L_kG|
 \le C_{d,\sigma}\Lambda
       \|D_v^2G\|_{\infty,\mathrm{compact}}\delta^{2-\sigma}
       \longrightarrow0.
 \tag{APOD4.2}
\]

The joint absolute continuity just proved makes essential source
bounds valid along every stopped actual law. Both actual Markov
restarts and the fixed lower lambda/2 remain available for the
large-set hitting and open-box support arguments.

Finally the one-phase class and all-offset cutoff family remain
closed under the kinetic coordinate changes in any d. Under
`t=t0+r^sigma t'`,
`x=x0+v0 r^sigma t'+r^(1+sigma)x'`, and `v=v0+r v'`, the new
unnormalized phase vector is
`(r^sigma(a+b dot v0),r^(1+sigma)b)`. If its norm is N>0, the old
ell equals `(N/r^sigma) ell_new`. This positive multiplier only
shifts the logarithmic offset to
`(u-log2(N/r^sigma)) mod 1`. Orthogonal velocity/spatial rotations
and the backward-characteristic reflection are equally compatible;
absolute values remove the irrelevant sign. The ellipticity bounds
and all constants above are structural.

APOD proves the complete occupation and null-set-avoidance interface
for one affine spacetime phase in every spatial dimension, including
d=2,3. The separate Holder consequence must retain this additional
structural hypothesis. No representation of a general coefficient of
both time and position by one affine phase is claimed.
