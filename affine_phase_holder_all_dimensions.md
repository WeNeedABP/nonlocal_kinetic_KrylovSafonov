# Interior Holder estimate for one affine spacetime phase in every dimension

Written by root, 2026-10-24. Complete proper-subclass candidate submitted
for a whole written audit. The unrestricted target is not claimed.

## APH1 — Statement with every extra hypothesis explicit

Fix d>=1, s in (0,1), and 0<lambda<=Lambda, and use exactly the target
domains D,Q. In addition to the target hypotheses assume that, for one
fixed (a,b) in R times R^d with a^2+|b|^2=1,

\[
 K(t,x,v,v+w)=A(at+b\cdot x,v,w)|w|^{-d-2s},
 \quad A(y,v,w)=A(y,v,-w),\quad \lambda\le A\le\Lambda,
 \tag{APH1.1}
\]

where A is measurable. Then there exist alpha in (0,1) and C finite,
depending ONLY on d,s,lambda,Lambda, such that

\[
 \|f\|_{C^\alpha((1/2,1)\times B_{1/2}\times B_{1/2})}
 \le C\bigl(\|f\|_{L^\infty(D)}+\|h\|_{L^\infty(Q)}\bigr).
 \tag{APH1.2}
\]

The constants are uniform over the normalized phase direction (a,b).
No invariance of f or h is assumed. Both right-hand norms are essential
norms, and exterior velocity values may be bounded measurable. The
classical domain in this proof is local C1 in t,x and C2 in v, with
compact-continuous derivatives. A broader interpretation involving only
conditionally convergent principal values is not silently included.

Arbitrary contrast and arbitrary radial/base-velocity oscillations of A
are allowed. The extra one-phase restriction is substantial: even when
d=1 it does not cover arbitrary independent measurable t,x dependence.
In d>=2 the autonomous included class A(b dot x,v,w) still depends on
only one spatial projection. This distinction is not removed by the
all-dimensional extension.

## APH2 — Frozen dependencies and exact dimensional replacements

Use the complete occupation theorem APOD1–APOD4 in
affine_phase_occupation_all_dimensions.md, frozen Git blob
e7a88741b6391056a79111948bcbe9cafe9cc1c4, together with its frozen
one-dimensional foundation affine_phase_occupation.md,
71593f11664fcca8abe8ee32dc977b33d26ca108. APOD has a whole separate
written review in affine_phase_occupation_all_dimensions_audit.md.

The complete PDE proof AHP1–AHP4 in affine_phase_holder.md, frozen
4c437f08517bd8adf88128e41ea43fb78b45a4c7, is dimension independent
after replacing its scalar occupation input by APOD. This section and
APH3 specify EVERY replacement, so this is not an appeal to an
unstated generalization.

Write sigma=2s and ell(v)=a+b dot v. Fix one u in [0,1) and define

\[
 a_0(v)=\lambda |\ell(v)|
 2^{-\lfloor\log_2|\ell(v)|-u\rfloor-u-1}
 \quad(\ell(v)\ne0),\qquad a_0=\lambda/2\quad(\ell=0).
 \tag{APH2.1}
\]

It lies in [lambda/2,lambda]. Use the actual custom kernel k_delta=a0
for |w|<delta and k_delta=A(at+b dot x,v,w) otherwise. APOD constructs
one Borel strong Markov law for each such coefficient and cutoff,
with dX=V dt, zero symmetrically compensated velocity drift and the
exact jump compensator. It proves a projected time-position occupation
modulus Omega(|E|)->0 uniform in all coefficients, cutoffs, offsets,
phase directions and starts in fixed comparison boxes. For each cutoff
the full spacetime occupation avoids every Lebesgue-null base set.

The proof of those assertions is all dimensional: rotate b to |b|e1,
use the monotone phase clock on each v1-band, and extend the transverse
transport map as a global bi-Lipschitz triangular homeomorphism. The
vector velocity coupling gives the Fourier-operator bound, hence
transverse density with exponent Q_d=d(1+sigma)/sigma. The killed law
is stopped at BOTH the band exit and the original bounded velocity
comparison exit. Counting excursions and removing the resonance and
band-boundary slabs proves the uniform modulus. None of these claims
requires a uniform joint endpoint-density estimate.

The geometric comparison inputs CB2–CB5 in
conditional_holder_bridge.md (2cd23572809bca17986841017590f6810fba2d10)
and the tail iteration NB2 in nonlocal_bridge.md
(98b0ccf67dd52113fa215e4a5e93707b4d44edf3) were already formulated
and proved in every d. Their constants now use the fixed structural
pair lambda/2,Lambda and APOD's structural modulus. Their generic
finite-big-jump change-of-measure support proof works for the actual
time-changed law; no independent physical-time additive baseline is
assumed. In d dimensions the small-jump error in that support proof
is bounded by C_d Lambda T rho^(2-sigma) in squared Euclidean norm,
which is exactly the required estimate.

## APH3 — Scaling, comparison and the complete conclusion

For the kinetic transformation

\[
 t=t_0+r^\sigma\tau,\quad
 x=x_0+r^\sigma\tau v_0+r^{1+\sigma}z,\quad v=v_0+r\zeta,
\]

put N=((a+b dot v0)^2+r^2|b|^2)^(1/2)>0. The normalized new direction
is (a',b')=((a+b dot v0)/N,rb/N), and
ell(v0+r zeta)=N(a'+b' dot zeta). The coefficient's phase scale
r^sigma N and additive phase constant are absorbed into A. Changing
the offset to u'=(u-log2N) mod1 makes the new a0 EXACTLY the old
a0(v0+r zeta), by the floor identity proved in AHP2. The cutoff is
delta/r. Thus the rescaled ACTUAL laws, not merely the original
coefficient class, remain in APOD's uniform family. Under backward
physical time and velocity reflection the direction becomes (-a,b)
and the new ell is minus the old reflected ell; its absolute value and
a0 are unchanged. Orthogonal spatial/velocity rotations preserve the
stable measure and all bounds.

Borel representative repair of A pulls back through the surjective
linear phase map and preserves the equation almost everywhere, by
Fubini. Extending A in its own phase/base-velocity variables preserves
the subclass. On a normalized strip clip only exceptional exterior
values of f to its essential bound. For either sign the nonnegative
function g=1 plus or minus f+H(t+1), H the essential source bound,
satisfies Tg-L_k g>=0 almost everywhere. With a nonnegative smooth
velocity cutoff chi equal to one on all comparison velocities, let
G=chi g. Nonnegativity gives L_kG<=L_kg at those bases. Evenness yields

\[
 |L_{k_\delta}G-L_kG|
 \le C_{d,\sigma}\Lambda
 \|D_v^2G\|_{\infty,\mathrm{compact}}\delta^{2-\sigma}
 =e_\delta\longrightarrow0.
 \tag{APH3.1}
\]

The function G_delta=G+e_delta(t+1) is a nonnegative a.e.
supersolution for the actual custom cutoff. APOD's joint occupation
absolute continuity permits its stopped classical Dynkin comparison
from every start. Cutoff extensions justify testing; receiving-velocity
overshoots see nonnegative values. The derivative bound in e_delta is
test dependent and is removed by taking delta to zero, before the
uniform oscillation conclusion.

CB3's large-set hitting and stack positivity, CB4's support/doubling
radius bound, and CB5's geometric covering recurrence therefore give
the same structural measure-to-point estimate as in AHP4, now in d
dimensions. One of 1+f and 1-f has its required early half-measure
set. For H small the later positivity gives OS, after sending delta
to zero. No minimizing extremal kernel is selected: such a kernel
could leave the phase class. All comparisons use the original k and
its explicitly constructed custom modifications.

Finally NB2 clips only the tails of the solution and changes only its
source. The original one-phase coefficient is invariant under each
subsequent kinetic rescaling, as checked above. The uniform OS thus
iterates, with intrinsic exponent beta in (0,min(1,sigma)) chosen
small enough for the nonlocal tail sum. The fixed interior covering
and Euclidean conversion give alpha=beta/(1+sigma) and (APH1.2).
Every constant depends only on d,s,lambda,Lambda. This completes the
proper-subclass theorem in every dimension, including d=2,3.

No bound uniform over arbitrary numbers of independently changing
phases is proved here. General measurable t,x coefficients cannot be
inserted into this theorem by an unquantified approximation argument.
