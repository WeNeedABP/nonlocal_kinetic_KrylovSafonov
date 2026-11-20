# Velocity convexification does not preserve the kinetic source

Date: 20 November 2026. Author: /root/duality_bridge.
Identifier: VCE34.
Status: exact countertest to a proposed auxiliary closure, using
an actual smooth constant-row kinetic solution. It is not a
counterexample to the repository's Holder theorem.

This was prompted by FHC/OHC's one-sided receiving-contact
question. The earlier CFL 6ee5dc5a1d3a90cb01fc99c318f3708a74c46e76
correctly diagnoses the loss of the matched velocity/gradient
ledger in a two-branch contact geometry. VPE32
dbe8949595b198bf16b926f677e2d84bd02cc431 correctly retains the
winning velocity in its inf-convolution equation. Both complete
sources were read. The example below strengthens the warning
to a genuine globally defined, smooth constant-coefficient
kinetic equation, including a coercive sublinear variant.

## 1. Exact positive kinetic solution

Work in one spatial and one velocity dimension. Let P_h be
the ordinary kinetic symmetric sigma-stable semigroup with
generator

    A=v partial_x+L_1,      0<sigma<2.

For f(x,v)=2-cos(x)exp(-v^2), define on 0<t<T

    H(t,x,v)=P_(T-t)f(x,v).                              (V1)

The bounded smooth terminal field satisfies 1<=f<=3.
The generator Af is bounded: v partial_x f is bounded,
and the stable action of the Gaussian factor is bounded
by its bounded second derivative on small marks and
its bounded amplitude on large marks. The standard
constant semigroup therefore gives

    1<=H<=3,
    (partial_t+v partial_x+L_1)H=0                       (V2)

classically for positive remaining time. In particular
the full original source is exactly zero.

Dynkin's formula for this bounded-generator test gives

    ||P_h f-f||_infinity<=h ||Af||_infinity.              (V3)

No uniform strong-continuity assertion for arbitrary
bounded functions is used; V3 is specific to this f.

Let m_h(x)=inf_v P_h f(x,v). At h=0,

    m_0(0)=1,          m_0(pi)=2.

Equation V3 implies

    |m_h(x)-m_0(x)|<=h ||Af||_infinity.                  (V4)

Thus m_h is nonconstant in x for all sufficiently small
positive h.

## 2. The global velocity convex envelope is exactly m_h

Every convex function of v bounded above on the whole
real line is constant. Since H is bounded, every global
convex minorant of v -> H(t,x,v) is therefore constant.
Its largest possible value is the infimum. Consequently

    conv_v H(t,x,v)=m_(T-t)(x),                          (V5)

independently of v.

There is also a smooth region where its spatial
derivative is definitely nonzero. Fix x in a small
neighbourhood of pi/4. The function f(x,.) has a unique
minimum at v=0, with a uniformly positive second
derivative there. Its gap outside a fixed small
velocity ball is uniformly positive.

V3 keeps all minimizers of P_h f inside that ball for
h small. The explicit kinetic semigroup representation

    P_h f(x,v)=E f(x+hv+int_0^h L_s ds, v+L_h)

shows convergence of its first and second v derivatives
and its x derivative to those of f, uniformly on fixed
compact sets. Differentiate the smooth terminal test;
the input v derivative is h partial_x+partial_v,
and bounded derivatives plus Levy continuity justify
the limit. The Hessian remains positive in the small
ball. There is a unique smooth minimizer v_h(x), and

    partial_x m_h(x)
       =partial_x P_h f(x,v_h(x))>c>0                   (V6)

near pi/4 for h small. Its time derivative is finite,
by the same classical semigroup regularity.

Put C(t,x,v)=conv_v H(t,x,v). Since C is independent
of v, L_1 C=0. At any smooth point from V6,

    (partial_t+v partial_x+L_1)C
          =partial_t m_(T-t)(x)+v partial_x m_(T-t)(x). (V7)

This is arbitrarily large as v tends to positive
infinity. Hence C satisfies no inherited upper kinetic
source bound by ANY finite constant, despite V2.

The failure is not caused by measurable coefficients,
singular measures, or a missing regularity assumption.

## 3. Coercivity does not repair the failure

Fix 0<beta<min(1,sigma). Choose a smooth nonnegative
P(v) which is zero on the small ball containing the
minimizers in Section 2, is coercive with growth
comparable to |v|^beta at infinity, has bounded second
derivative, and is globally beta-Holder. For example
use a smooth nonnegative affine-tail cutoff of
(1+v^2)^(beta/2)-C_0.

Its full stable action is bounded:

    sup_v |L_1 P(v)|
       <=C int min(|w|^2,|w|^beta)nu(dw)<infinity.      (V8)

For any fixed epsilon>0, let H_tilde=H+epsilon P.
Then H_tilde is nonnegative, smooth, coercive in v,
and satisfies

    (partial_t+v partial_x+L_1)H_tilde
                         <=epsilon ||L_1P||_infinity.  (V9)

Its velocity growth is sublinear. Every convex global
minorant of a function with this upper growth is still
constant: a nonzero supporting affine slope would
exceed the sublinear upper bound along one ray.
The constant convex envelope is its velocity infimum.

Near the smooth region of Section 2, that infimum is
unchanged because P is zero at the unique original
minimizer and nonnegative elsewhere. Thus V6--7
still hold and violate any finite inherited source
bound, including the one in V9.

## 4. Exact lesson for the research continuation

A barycentric representation of the constant velocity
envelope may use very large balancing velocities with
very small weights. Its value cost can vanish for a
sublinear height while its transport contribution does
not vanish. Averaging velocities without controlling
the matching spatial jets loses the kinetic ledger.

This does not invalidate a finite symmetric-tree
identity or a genuinely source-paid dynamic
regularization. It excludes the shortcut

    original upper kinetic source
       -> take the global velocity convex envelope
       -> retain the same upper kinetic source.

In particular a one-sided residual on an actual
occupation measure cannot be promoted by invoking
that shortcut. The receiving/contact/physical-time
transfer must be proved on its declared carrier.

All functions here are smooth constant-row examples.
No rough-row counterexample to the target is asserted.

