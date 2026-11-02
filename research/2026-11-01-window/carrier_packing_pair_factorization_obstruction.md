# Why the high-contrast hitting row is not an exact independent-pair row

Date: 2026-11-02. Author: `/root/carrier_packing`.
Status: complete candidate; independent audit requested. This identifies
an exact distinction between a controlled relative process and the
difference of independent actual kinetic paths. It is not a universal
pair-polarity theorem.

## PFO1. Every actual marginal has full phase support

In the scalar globally stable-comparable class, for every t>0 and
every nonempty open phase rectangle U in R^2,

    P((X_t,V_t) in U)>0.                           (PFO1)

The same is true with a fixed bounded-jump cutoff retaining a small
stable floor. This is the two-coordinate extension of STR1 in
`direct_spatial_support_and_hps_tag_rigidity.md`.

Here are the additional details. Condition initially on a sufficiently
small rectangle about a phase point (x_0,v_0) with positive probability.
Choose two distinct times 0<s_1<s_2<t. For any desired terminal phase
(x_*,v_*), solve the nonsingular two-by-two system

    w_1+w_2=v_*-v_0,
    (t-s_1)w_1+(t-s_2)w_2=x_*-x_0-tv_0.            (PFO2)

Ignore a zero prescribed mark. In the bounded-jump version split a
nonzero mark into finitely many equal small marks in its time band.
Small disjoint time neighborhoods and small mark neighborhoods keep
both terminal errors within the desired open rectangle. Choose one
finite deterministic EVEN retained mark channel with positive density
on the finitely many required nonzero mark neighborhoods and their
reflections, bounded by the original lower row.

STR1's finite-jump likelihood changes the row above epsilon to this
fixed channel while preserving the original small-mark row. Its
prescribed finite macro event has probability p_0>0, independently
of sufficiently small epsilon. Under that changed law the remaining
small-jump martingale has E sup|M_epsilon|^2<=C t epsilon^(2-sigma).
It controls the velocity error directly and the position error by
t sup|M_epsilon|. Choosing epsilon so its bad-error probability is
less than p_0/2 gives a positive-probability intersection. No
independence between the macro event and the small martingale is
needed. The changed law is absolutely continuous with respect to
the actual law, proving PFO1. The no-macro case is handled by the
same no-jump event. History-dependent predictable rows are allowed.

## PFO2. A rectangular identity forced by independence

Let Z=(X,V) and Z'=(X',V') be independent actual laws of this class.
Their individual rows may depend on their entire respective histories.
Suppose, for a contradiction, that their summed relative jump row
is exactly

    K_t(w)+K'_t(w)=A(Z_(t-)-Z'_(t-)) j_sigma(w)     (PFO3)

for dt dP dP' dw-almost every source/mark, where A is bounded and
continuous on R^2 minus the origin. Integrate over any fixed finite
nonzero annulus, and choose a deterministic t>0 at which the asserted
identity holds. Ordinary dt-diffuse compensators make fixed-time
velocity jumps null, so Z_(t-)=Z_t almost surely.

Conditional expectation given Z_t=z and Z'_t=z' gives

    k_1(z)+k_2(z')=c A(z-z')                       (PFO4)

for mu_t times mu'_t-almost every pair, where c>0 is the annulus
mass of j_sigma. Independence is essential: each conditional
individual annular rate depends only on its own endpoint z or z'.
Both phase marginals have full support by PFO1.

Use two independent samples from each marginal and cancel the four
k terms. For almost every quadruple,

    A(z_1-z_2)+A(z_3-z_4)
                    -A(z_1-z_4)-A(z_3-z_2)=0.     (PFO5)

On the open set where these four differences are nonzero the left
side is continuous. The product of four full-support probability
measures gives positive mass to every nonempty open rectangle, so
a continuous function vanishing almost everywhere there vanishes
everywhere there. Thus PFO5 holds for every such off-diagonal
quadruple. This argument does not assume either marginal has a
density.

## PFO3. The identity forces constancy, and HPH violates it

Fix distinct z_2,z_3,z_4 with all other differences in PFO5 nonzero,
and let z_1 approach z_2 through arbitrary nonzero differences. The
other three terms have ordinary limits. PFO5 therefore forces A(h)
to have one finite limit as h approaches the origin, independent of
the approach.

In fact this proves a stronger general assertion. Extend A at zero
by that limit. The four-point identity then holds everywhere by
continuity. Substituting z_1=x+h, z_2=0, z_3=x, z_4=x gives
A(x+h)-A(x)=A(h)-A(0). Thus A-A(0) is a continuous additive
function, hence linear. Boundedness makes it zero. Every bounded
relative-state amplitude continuous off the origin and admitting
the exact independent factorization PFO3 must therefore be CONSTANT.
This strengthening was observed independently by `/root/direct_route`.

The HPH amplitude

    A(d,y)=a(sgn(d)y/[(1+sigma)|d|]^(1/(1+sigma)))

does not have that property. Along d=0,y->0 it is one. Choose u_0
with a(u_0)<1 and take d>0 decreasing to zero with
y=u_0[(1+sigma)d]^(1/(1+sigma)); its value is a(u_0). The HPH
amplitude is continuous at every nonzero phase point, so every
premise of PFO2 except the proposed pair realization is satisfied.
Consequently no two independent actual full-support kinetic laws
can have EXACTLY this summed relative row. The argument even
allows different individual kernels and history-dependent rates.

This is an exact factorization obstruction, not a statement that
all independent pairs remain phase-polar at arbitrary contrast.
It does not exclude a different relative row from producing a
similar hitting mechanism, an approximation with varying laws, or a
phenomenon confined to a source-restricted pair ensemble. The HPH
single-process result and the independent-pair research question
must therefore remain separate.

## PFO4. A fixed-law quantitative approximation obstruction

For any fixed two full-support phase marginals mu,mu', there is also
a positive L1 gap between the HPH amplitude A(z-z') and ALL separated
amplitudes f(z)+g(z'). The constant is law-dependent and need not
remain positive along varying marginals.

Indeed the preceding contradiction supplies one off-diagonal
quadruple with a nonzero rectangular defect. By continuity choose
four small open neighborhoods U_1,...,U_4 on which the defect has
absolute value at least eta>0. Let p_1,p_3 be their positive mu
masses and p_2,p_4 their positive mu' masses. For
E(z,z')=f(z)+g(z')-A(z-z'), the separated terms cancel in its
rectangular combination. Integrating the triangle inequality over
the product of these four restricted marginals gives

    eta p_1 p_2 p_3 p_4
                    <=4 integral |E(z,z')|mu(dz)mu'(dz').

Thus the right-hand integral has a strictly positive lower bound
uniform over f,g. The same statement holds for the conditional
annular rates in PFO2, after their fixed normalization. This does
not give a uniform error for changing laws, a shrinking relative
phase tube, or a current-source restriction. Those are the relevant
additional qualifications for any attempted pair approximation.
