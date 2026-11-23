# Scoped audit of the contact mollification stripe obstruction

Date: 22 November 2026. Auditor: `/root/proof_challenge`.

Reviewed `notes/contact_mollification_commutator_stripe_lower_bound.md`,
exact Git blob `fb65b378f5ed5677c57be9b0018c3c5c05fe2c2b`.

**Verdict: NO_GAP_FOUND in M1--M11 and the declared auxiliary scope.**
The auditor authored the antecedent periodic-stripe/Schur-complement
diagnostic, but did not author this mollification estimate. This is an
independent reconstruction of the new frozen deduction from that shared
input, not an independent-origin review of the underlying stripe example.

## 1. Uniform individual contact localization

The exact Schur reduction makes U independent of v. At every scalar
contact x_i, the global envelope-height bound yields
`1-G_L(x_i)<=eL^2/8`, and comparison with x_i plus or minus one
period gives `|G_L'(x_i)|<=eL/2`.

For contacts sharing one supporting scalar slope p,
`p=e x_i-G_L'(x_i)`. Since e>0, all x_i lie within L/2 of p/e.
Their barycenter lies in the same interval, so every individual
`|x_i-x|<=L`, including contacts with arbitrarily small weight.

In the completed-square coordinate
`zeta=v+(b/c)x`, equality in the active convex-envelope
representation forces equality in the strictly convex quadratic
Jensen inequality. Thus every zeta_i equals zeta. It follows that
`v_i-v=-(b/c)(x_i-x)`. The fixed smooth Qbar bounds b/c uniformly
on the compact time interval, independently of the scalar q.
This proves M6 and the trace-stress estimate M1. No lower bound
for q survives in these geometric constants.

## 2. Nonvanishing native stress pairing

The contact values are uniformly 1+O(q_f L^2), so their integral
against the lifted sender is M+O(q_f L^2 M). The periodic
zero-mean function G_L-m has a primitive bounded by C L.
Integration by parts against the fixed smooth sender therefore
gives M8.

Taylor's formula and the exact barycenter identity then imply

    integral S_L:D^2G_L
      =integral G_L dmu_L-integral G_L w
      ->(1-m)M.

All contacts and connecting segments lie in one common compact by
M6. A cutoff equal to one there supplies a compact smooth test at
each fixed L, so distributional testing creates no tail or support
problem. The lack of a uniform bound on D^2G_L is precisely why
small stress mass does not force the pairing to vanish.

## 3. Mollification and feature loss

For a fixed compact smooth mollifier, integrating the same bounded
periodic primitive against its derivative gives
`||G_L^epsilon-m||_infinity<=C L/epsilon`.
At contacts G_L is uniformly close to one. The reverse triangle
inequality then gives the displayed uniform expansion of
`|G_L^epsilon-G_L|`, proving M3 for every schedule
epsilon/L->infinity.

Also `||D^2G_L^epsilon||_infinity<=C epsilon^(-2)`.
Positivity of the stress and its mass bound give M4.
These two estimates exhibit the exact incompatibility: coarser
mollification makes the stress test harmless while losing a fixed
amount of the own feature on the actual contact measure.

## 4. Contact resources and native parameters

G_L and its envelope are independent of velocity. Thus the full
velocity paired curvature, jump energy, exponential birth and
receiving gap vanish at genuine contact fibers. Taking the original
row to equal lambda also makes the coefficient residual zero.

On the compact contact set,
`|YG_L|=|v G_L'|<=C q_f L`.
For q_f=alpha^(r_*), L=alpha^(1-r_*+eta_*),
the stated exponents in M11 follow:

    q_f L=alpha^(1+eta_*),
    q_f L/alpha=alpha^(eta_*),
    q_f L^2/alpha=alpha^(1-r_*+2eta_*).

The uniform floor G_L>=exp(-1/2) justifies conversion from G_L to
F_L. The complementary cosine sign has the same bounds and exact
product exp(-1/2). All statements remain true for smaller q(r).

At noncontact phases with |sin(2pi x/L)|=1,
`|YF_L|=pi|v|/(alpha L)`. Thus the original full source bound
fails on every fixed nonzero-velocity region as L shrinks. This
failure is explicitly stated and is essential to the result's scope.

## 5. Conclusion of the review

The diagnostic disproves an inference from contact stress, full
contact velocity curvature, and small contact material derivative
alone to vanishing native stress pairing or harmless mollification.
It does not disprove any estimate that genuinely uses the full
original equation between contacts. In particular it is not a
counterexample to the repository's classical Hölder target.

