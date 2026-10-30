# Finite-probe correctors: exact dual algebra and the missing coercivity

Date: 2026-10-30. Author: `/root/matrix_source_trace`.
Status: checked reduction and obstruction accounting. No finite-probe
feasibility theorem is proved. This note records precisely what a joint
row/corrector optimization would have to add to NCF/MPR.

Frozen sources read in full:

- NCF, `../2026-10-30-window/current_common_state_narrow_cap_field.md`,
  Git blob `4590b4f1ea7698d90135d2d112aff62c77958577`.
- MPR, `../2026-10-30-window/scalar_margin_preserving_row_changes.md`,
  Git blob `acdb76f3e77a92916ba011b54cd466ebc5c56ca6`.
- OLU, `../2026-10-29-window/binary_original_law_spatial_tag_upgrade.md`,
  Git blob `dff516979027fa63cb85d0d789f7e5fd17514f06`.

## FCD1. A finite relaxed-control dual problem

Fix compact smooth probes phi_1,...,phi_n, a finite physical horizon,
and the prescribed initial tagged probability. In a compact relaxed
actual-law/control class C with one fixed structural row interval,
write

    R_j(P)=E_P integral (L_k-L_m)phi_j(t,Z_t)dt,
    g_c=sum_j c_j phi_j,
    V_alpha(c)=inf_(P in C) [J_alpha(P)+alpha c.R(P)].

Here J_alpha is a tagged terminal deficit, or another explicitly paid
linear path cost. The coefficient m is a fixed comparison row. Compactness,
continuity and convexity must be checked for the chosen probes and cost;
ordinary compact smooth generator probes fit the established relaxed
control interface. Randomization of two actual controlled laws preserves
that class and makes these finite observables affine.

Under those hypotheses, V_alpha is concave. If it has a finite maximizer
c_* and the usual attained-minimum supergradient description applies,
then zero belongs to the convex hull of residual vectors of its minimizers.
A corresponding randomized minimizing law has R=0. This is the standard
finite-dimensional saddle-point implication, not a proof that a finite
maximizer or a suitably small-cost minimizing law exists.

Even if the full residual set contains a ball of radius r_n around zero,
while 0<=J_alpha<=1, the resulting elementary coercivity is only

    V_alpha(c)<=1-alpha r_n |c|.

It bounds a possible maximizing multiplier at order 1/alpha. Such a
bound does not keep alpha*g_c as an O(alpha) perturbation. A uniform
bound on c_*, or a different argument preserving the sharp classifier,
is a substantive additional requirement.

## FCD2. Exact local algebra for a tag-dependent corrected selector

Use the reflected forward convention A^k U_alpha=0 for the original
classical field. Let e_I=1-2I, write

    m=(lambda+Lambda)/2,
    b=(Lambda-lambda)/2,
    a=Lambda/2,
    F_w=e_I D_w U_alpha+alpha D_w g,

and temporarily use the exact selector q=m-a sign(F_w). It lies in
[lambda/2,Lambda+lambda/2], and it is even in the velocity mark. Smooth
clipping of the sign gives the ordinary explicit smoothing remainder.
At each frozen state and mark,

    (q-k)e_I D_w U_alpha+alpha(q-m)D_w g
       =(q-m)F_w+(m-k)e_I D_w U_alpha
       <=-(a-b)|F_w|+b alpha |D_w g|.                 (FCD1)

The factor 1/2 is inserted when integrating the paired generator.
This follows from (q-m)F_w=-a|F_w| and
|D_w U_alpha|<=|F_w|+alpha|D_w g|. The positive margin is a-b=lambda/2.

After the actual-law construction, localization, initial deficit and
overshoot payments, FCD1 supplies an O(alpha) upper bound on the
corrected objective, with a constant growing with the fixed smooth
generator norm of g. The term b alpha |D_w g| is the original contrast
debt. It is not eliminated by selecting q against the corrected field.
The selection minimizes a local expression; U_alpha solves one original
row equation, not an asserted Bellman equality. Thus this selector is not
automatically a global minimizer in FCD1's relaxed control problem.

This selector uses the retained tag I. If prelimit common-state rows are
required, additional work is needed. A scalar limiting equation proved
separately for both tags would itself be enough for the intended scalar
communication argument, but it has not been obtained here.

## FCD3. Why the simplest common-state correction has the wrong weight

Replacing U_alpha by U_alpha-alpha g in NCF's common selector changes
its argument to

    gamma D_w U_alpha-alpha gamma D_w g.

The dual force therefore has a gamma weight. It does not directly
select the unweighted scalar-forward residual in FCD1. Replacing this
by gamma D_w U_alpha-alpha D_w g creates a different problem: on an
active cap, division by |gamma|>=2alpha costs order |D_w g| rather than
order alpha |D_w g|. That loses the sharp cap budget.

At the algebraic level the alternative

    gamma D_w U_alpha-alpha gamma^2 D_w g

retains an O(alpha |D_w g|) cap error after that division. An exact
field realization such as U_alpha-alpha gamma*g has additional second
product differences, including alpha times products of increments of
gamma and g. Those terms, both tagged caps, the actual-law construction,
and the limiting finite-probe constraints would have to be proved.
The displayed argument is a candidate local correction, not such a proof.

For a literal corrected field W=U_alpha-alpha g, its original-row
forcing is -alpha A^k g. Under the newly selected row q this is not
an endpoint term of the actual q-law without also retaining the
(q-k) contribution. Bounding it absolutely gives constants involving
A^k g; it does not produce an inward dual residual by itself.

## FCD4. OLU needs the sharp error at its original exponent

OLU uses the two classification levels separated by

    epsilon=alpha*s/(16(1+sigma))

at a fixed positive observation radius exp(-s). Its receiver deficit is
O(alpha), so division by epsilon leaves a bound of order 1/s independent
of alpha. An O(sqrt(alpha)) transfer through a fixed-annulus likelihood
would instead yield order alpha^(-1/2)/s. It gives no fixed-s limit.

More generally, if the deficit is delta_alpha with delta_alpha/alpha
unbounded, the sharp alpha-power modulus only guarantees a separation
of the relevant level sets at a scale comparable to

    exp[-C delta_alpha/alpha].

That scale can tend to zero before the law limit. Renaming delta_alpha
as a new exponent does not change this original modulus computation.
This explains why an arbitrary finite-annulus likelihood transfer is
not already the desired scalarization.

There is also an order-of-limits issue for finite-probe correctors.
Bounds uniform in alpha for each n, but with constants C_n increasing
with the number of probes, may give OLU risk constants increasing with
C_n. Taking n to infinity then need not retain spatial readability.
One needs either uniform sharp-budget/risk bounds, or one fixed finite
family of probes already sufficient for a quantitative overlap
contradiction, or another justified compactness mechanism.

## Remaining executable question

Prove residual interiority inside a class of laws whose sharp
classifier budgets remain uniformly O(alpha), or prove a uniformly
controlled dual optimizer for a probe family sufficient to force
scalar communication. FCD1--FCD4 identify the missing obligations;
they do not assert that such an optimizer exists or that a growing
corrector norm is harmless.
