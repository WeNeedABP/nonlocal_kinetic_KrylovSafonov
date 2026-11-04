# Solution-value activity can be conjugated to a symmetric velocity kernel

Date: 3 November 2026. Author: `/root/counterexample`.
Status: complete proper-class candidate with an explicit external theorem;
independent audit requested. Abbreviation: SVH.

This gives a monotone dependent-variable conjugacy for a solution-value
factor multiplying a symmetric receiving kernel. The pure scalar stable
case already belongs to the repository's stronger inherited theorem for
arbitrary scalar activity a(t,x,v); here it receives an alternate proof.
The general symmetric receiving factor J is the potentially broader
scope. The transform does not symmetrize an arbitrary increment-even
row. The unrestricted saved problem remains unresolved.

## SVH1. Statement, including the precise extra factorization

Write sigma=2s. Retain the exact original bounded classical solution,
domain, essential source h, increment evenness and stable bounds.
Suppose additionally that its full receiving-velocity row factors as

    K(t,x,v,v')=a(f(t,x,v)) J(t,x;v,v'),              (SVH1)

where a is ONE fixed Borel function of a real variable, and

    0<a_-<=a(u)<=a_+<infinity,
    J(t,x;v,v')=J(t,x;v',v)>=0,
    j_-|v-v'|^(-d-sigma)<=J<=j_+|v-v'|^(-d-sigma).   (SVH2)

The bounds and symmetry for J may be imposed globally in velocity;
only the original source rows enter the equation. The original
increment-even condition is still required. In this factorization
it means that the corresponding J row is increment-even at original
sources. Receiver symmetry alone is not being substituted for that
original hypothesis.

There is a structural positive Euclidean Holder exponent and an
interior estimate for this proper class. Its constants depend on
d,sigma,a_-j_-,a_+j_+ and a_+/a_-, with no derivative or continuity
bound on a or J. In particular, for

    K(t,x,v,v+w)=a(f(t,x,v))|w|^(-d-sigma),
    lambda<=a<=Lambda,                              (SVH3)

the EXACT requested estimate holds with constants depending only
on d,s,lambda,Lambda. Arbitrary measurable choices of a between
the fixed bounds are allowed, including sharp changes between the
two color levels. This scalar conclusion is inherited from RF/HHC
even for arbitrary a(t,x,v), and is not claimed as new theorem scope.

More generally, if only the original lambda,Lambda bounds and an
additional fixed activity contrast kappa=a_+/a_- are retained,
the resulting constants can be expressed in terms of
d,sigma,lambda,Lambda,kappa. This additional kappa must be stated;
it is not automatically a new structural constant for an arbitrary
factorization. In (SVH3), kappa is already controlled by Lambda/lambda.

## SVH2. The monotone transform and a measurable chain rule

Define

    Phi(u)=integral_0^u a(r)^(-1)dr,
    g=Phi(f),                 beta=Phi^(-1).        (SVH4)

Extend a outside the bounded range of f with the same positive
bounds if necessary. Then Phi is globally increasing and bi-Lipschitz,
Phi(0)=beta(0)=0, and

    |u-u'|/a_+<=|Phi(u)-Phi(u')|<=|u-u'|/a_-,
    Lip(beta)<=a_+,        ||g||_infinity<=M/a_- .   (SVH5)

No classical derivative of a is needed. Here is the exact chain-rule
argument. Let E be the null set of real values where Phi is not
differentiable with derivative 1/a. On any compact original classical
patch, f is C1 in the phase variables and locally Lipschitz. For each
coordinate, along almost every line, the part of f^(-1)(E) on which
that coordinate derivative is nonzero has one-dimensional measure zero:
cover it by countably many intervals on which the derivative has a fixed
nonzero sign and is bounded away from zero, so the local inverse is
Lipschitz and takes a null set to a null set. Fubini then shows

    Df=0 almost everywhere on f^(-1)(E).

At every point where f is differentiable and Df=0, Lipschitz continuity
of Phi makes Phi(f) differentiable with derivative zero. Elsewhere,
outside the exceptional inverse image, the ordinary chain rule applies.
Thus, almost everywhere on the original source region,

    Tg=(Tf)/a(f),     T=partial_t+v.grad_x.          (SVH6)

In particular no singular source is produced at a discontinuity of a,
or when f takes a value in the exceptional set. On that inverse image
the original material derivative is zero almost everywhere, and the
original equation still supplies the corresponding right-side identity.

The transformed source is h/a(f), with essential bound H/a_-.

## SVH3. Exact symmetric secant kernel

For each fixed (t,x), define

    B(v,v')=J(v,v') [f(v')-f(v)]/[g(v')-g(v)]       (SVH7)

when the two values differ. When they agree, both numerator and
denominator are zero because Phi is injective; assign any fixed
number in [a_-,a_+] to the quotient, for example a_-.
The resulting measurable kernel is source/receiver symmetric and obeys

    a_-j_- |v-v'|^(-d-sigma)<=B(v,v')
                               <=a_+j_+ |v-v'|^(-d-sigma). (SVH8)

The exact identity, including equal-value pairs, is

    [g(v')-g(v)]B(v,v')=[f(v')-f(v)]J(v,v').       (SVH9)

Consequently the transformed equation is

    Tg=L_B g+h/a(f)                               (SVH10)

inside the ORIGINAL source cylinder. The transformed kernel need
not be increment-even. It is instead a symmetric receiving kernel,
so the divergence-form regularity input below is the applicable one.

For the particular g, its symmetric-truncation principal value in
(SVH10) agrees exactly with that of L_J f by (SVH9). At original
sources J is increment-even, so the latter is defined by the local
classical second difference and the bounded exterior tail. One need
not claim pointwise principal values for B acting on every unrelated
smooth function; the symmetric bilinear form suffices.

For a compactly supported smooth velocity test psi,

    integral psi L_B g
      =-(1/2) integral integral
          [g(v')-g(v)][psi(v')-psi(v)]B(v,v')dv'dv.  (SVH11)

Both the small-mark and far-tail passages are justified directly.
Near the test support, f and g are locally Lipschitz and sigma<2,
so the paired product is bounded by C|v-v'|^2 times the stable
density. When a receiver is outside the local classical region,
its distance from the compact test support is positive and its
value is bounded. Thus the far contribution is integrable without
any regularity of the true exterior.

This also verifies the weak-solution interface: g is locally
continuous in time with L2 values, has local velocity H^s regularity
and bounded exterior values, and Tg belongs locally to L2(H^(-s)).
These statements follow from its local Lipschitz regularity and
(SVH10)--(SVH11). Tests on compact subcylinders suffice; individual
classical derivative bounds are never used in the final estimate.

## SVH4. Checked primary regularity input

The external input is Theorem 1.5 of Imbert--Silvestre,
*The weak Harnack inequality for the Boltzmann equation without cut-off*,
arXiv:1608.07571v3 (21 February 2019), published in JEMS 22 (2020),
507--592, DOI 10.4171/JEMS/928. Its bounded weak-solution estimate is
local in the source cylinder and permits bounded velocity exterior data.
I inspected the COMPLETE Theorem 1.5, assumptions (1.3)--(1.7), and
the weak formulation in Definition 5.7 in the retrieved v3 PDF.

Primary sources:

* [arXiv record, version history and PDF](https://arxiv.org/abs/1608.07571),
  whose retrieved PDF identifies itself as v3;
* [publisher record](https://ems.press/journals/jems/articles/16575).

Here are the direct verifications for the new kernel, so the external
input is not invoked merely from a keyword match. Put c_-=a_-j_-,
c_+=a_+j_+. For every compactly supported test zeta, its symmetric
form gives

    -<L_B zeta,zeta>
      >=(c_-/2) integral integral
          |zeta(v')-zeta(v)|^2 |v-v'|^(-d-sigma)dv'dv.

For either a row or a column,

    integral_(|v'-v|>r) B(v,v')dv'
                           <=c_+ |S^(d-1)| r^(-sigma)/sigma.

For each unit direction e,

    integral_(|w|<r) ((w.e)_+)^2 B(v,v+w)dw
             >=c_- |S^(d-1)| r^(2-sigma)/[2d(2-sigma)].

Finally B(v,v')-B(v',v) is identically zero. Both cancellation
expressions, including the critical sigma=1 case, therefore vanish
exactly. These calculations supply all required coercivity, tail,
nondegeneracy and cancellation constants from d,sigma,c_-,c_+.

## SVH5. Original interior domain and estimate

Apply the checked theorem to g on fixed interior kinetic cylinders.
This avoids asking for a uniform individual Sobolev norm up to the
boundary of the original classical region. To make the geometry
explicit, choose a fixed r_*>0 with r_*<=1/8 and r_*^sigma<=1/8.
At a target point (t_0,x_0,v_0), use

    t=t_0+r_*^sigma tau,
    v=v_0+r_* z,
    x=x_0+r_*^q xi+r_*^sigma tau v_0,
    -1<tau<=0, |xi|,|z|<1.

Its source patch stays strictly inside the original region: t>3/8,
|v|<5/8, and |x|<1/2+1/16+1/64<1. The transformed symmetric
kernel retains c_-,c_+ after kinetic scaling; the forcing is
multiplied by r_*^sigma. The kernel is defined globally in velocity,
so the slightly enlarged kernel ball used in the external theorem
is available even though its equation is required only locally.

The theorem yields a fixed positive Euclidean exponent theta and
local estimates with uniform constants at every such target point.
Pairs of sufficiently small Euclidean distance share one of these
uniform patches (take the later time as t_0); larger distances are
paid by boundedness. Hence

    ||g||_(C^theta(target))<=C(d,sigma,c_-,c_+)(M+H)/a_-.

Using f=beta(g) and (SVH5),

    ||f||_(C^theta(target))
       <=C(d,sigma,c_-,c_+) (a_+/a_-)(M+H).         (SVH12)

For (SVH3), c_-=lambda and c_+=Lambda, proving the original
structural conclusion in that subclass. A common arbitrary
time/position/mark dependence can be carried by J; no derivative
of that common symmetric kernel is introduced by the transform.

If one starts from the original lambda,Lambda bounds and an activity
contrast kappa, the source rows of J lie between lambda/a_+ and
Lambda/a_-. A symmetric extension outside the original source
velocity ball preserves these bounds: keep every pair with at least
one original source, use symmetry for its reverse, and assign a
fixed stable density when both velocities are outside. The given
symmetry makes this consistent. Such a change does not affect the
original equation. Then B can be bounded between lambda/kappa
and kappa Lambda. This explains the stated additional-kappa version.

## SVH6. Provenance and exact remaining scope

The initial targeted search for enthalpy, Kirchhoff, solution-value and
conjugacy variants did not identify this transform. A later full source
reconciliation recovered the stronger inherited SCALAR activity theorem:

* `../../radial_factorization.md`, frozen
  `2976bbe198b02b44ac166bae5c9d8d3e36d5a2d3`, RF1--RF5;
* `../../hilbert_factorization_holder_corollary_20261027a.md`, frozen
  `91d0e17d7e2a61655f7f81243d59059d028f830a`, HHC1--HHC6.

Both complete notes were recovered and read. They already prove the
exact classical Holder conclusion for arbitrary scalar
`K(t,x,v,v+w)=a(t,x,v)|w|^(-d-sigma)` with the original stable bounds.
In HHC this is the one-dimensional Hilbert factorization b=a, c=1,
with factor product at most Lambda. No solution-value restriction is
needed there. Therefore the special case (SVH3) is an ALTERNATE
enthalpy proof of an inherited class, not a newly regular class or a
new exclusion of arbitrary scalar color activity.

The general factorization (SVH1)--(SVH2) allows an arbitrary symmetric
receiving kernel J with no asserted uniform separated/Hilbert factor
norm. Its solution-value conjugacy therefore need not fall within the
inherited RF/HHC quantitative classes. The precise new scope, insofar
as it is not covered by other inherited results, is this symmetric-J
factorization and its explicit measurable chain-rule/weak-solution
interface. This is an elementary application of the established
Imbert--Silvestre divergence-form theorem, not a new proof of that
theorem or of the unrestricted research target.

The factor a must be ONE function of the scalar solution value.
Allowing an unrelated a(t,x,v,w), or different solution-value factors
for different marks, destroys this scalar secant symmetrization.
Likewise the receiving kernel J must have the stated symmetry.
An arbitrary original increment-even row has neither property.

For the actual near-binary research profiles, the result shows that
different low/high scalar activity levels alone are not a counterexample
mechanism when they arise through (SVH1). It does not show that actual
receiving-energy smallness enforces this factorization, or that the
unpaid signed reference defect has a rank-one dependence on color and
mark. Those remain separate obligations.
