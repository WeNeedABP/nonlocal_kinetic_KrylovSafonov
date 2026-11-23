# PGM35 — Finite polynomial currents have a kinetic Gramian floor

20 November 2026. Author: `/root/original_law`.
**Finite-moment theorem and a polynomial version of the DMT ledger;
independent audit requested.** No target Holder conclusion is claimed.

Exact inputs: DMT35 v2 `79fd02a2ca2385fb08a6f745c8c6ab1846f75d01`;
HCV35 v2 `11c8913cf564cec53292e92808da4afb71811d2d`;
PCM35 `d3cee0810869715bb79909b7dcfa985fc45a591b`; and SCR35
`6bda482c6d2f0c4a0f6c9975dfdb9cbb727af0af` in its declared changed
compatible-row construction scope. The polynomial reweighting source
inequality is already present in FPT,
`research/2026-10-28-window/finite_degree_polynomial_transport_budget.md`,
`d24b0638e16e91739b274fafc75d14c8d0dcfd07`, especially FPT5.
Its complete proof and PBO,
`cutoff_polynomial_terminal_open_box_support.md`,
`5df855a7c457bcaa7dc56f69e56139f3951b4044`, were read here.
PBO is an actual-law open-box theorem. The result below instead needs
only a finite list of genuine polynomial moment identities, and does
not assert an open-box lower bound for arbitrary Borel sets.

## G1. A fixed-degree square inequality at every original source

Fix `0<sigma<2`, a bounded mark radius R>0, and an even row
`lambda<=k(a,w)<=Lambda`. The operator in this note is explicitly

    L_(k,<R)P(a)=(1/2) integral_(|w|<R)
                    [P(a+(0,w))+P(a-(0,w))-2P(a)]k(a,w)nu(dw),
    nu(dw)=|w|^(-d-sigma)dw.

Let P be ANY phase polynomial of degree at most n. All constants below
are uniform in its coefficients and in the source a. Set

    Gamma_0 P(a)=integral_(|w|<R)
                          |P(a+(0,w))-P(a)|^2nu(dw).

Then

    |L_(k,<R)P(a)|
       <=C_(n,d,sigma) Lambda R^(-sigma/2)
                                      sqrt(Gamma_0 P(a)).       (G1)

Here is a proof which also specifies why infinite small-mark mass is
harmless in this FINITE-degree assertion. The even second difference,
as a polynomial in w, has no constant or linear term. On the
finite-dimensional space of such even polynomials on the unit ball,
both `integral|Q(w)|nu(dw)` and `sqrt(integral|Q(w)|^2nu(dw))`
are finite norms. Their norm comparison is uniform. Rescaling w by R
gives the factor `R^(-sigma/2)`. Finally

    integral |delta_w^2 P(a)|^2nu(dw)<=4 Gamma_0 P(a).

This proves G1. Its constant is not asserted to be bounded as n grows.

The exact product rule and the lower row bound give

    L_(k,<R)(P^2)=2P L_(k,<R)P+Gamma_k P
       >=(lambda/2)Gamma_0 P-C_n R^(-sigma)P^2.         (G2)

The constant C_n includes its displayed ellipticity dependence.
Let `A_R={R/2<|w|<R}`. Since
`|u-v|^2>=|u|^2/2-|v|^2`, G2 implies

    L_(k,<R)(P^2)(a)
       >=c_0 integral_(A_R) P(a+(0,w))^2nu(dw)
                                      -c_n P(a)^2,
    c_0=lambda/4,       c_n=C_n R^(-sigma).            (G3)

This is a positive finite-channel receiving inequality for polynomial
squares, with a finite loss at the ORIGINAL source. There is no
coefficient translation and no source-receiver symmetry assumption.

## G2. Only moments through degree 2n are needed

Let `mu_t`, `0<=t<=T`, be probabilities with finite moments through
degree 2n and enough local uniform integrability to read the following
identities. Assume `mu_0=delta_(a_0)` and, for every time-dependent
polynomial Q of degree at most 2n,

    d/dt <mu_t,Q_t>
      =<mu_t,(partial_t+v.grad_x+L_(k_t,<R))Q_t>        (G4)

in the weak absolutely continuous sense. The rows may be time dependent
and merely measurable, with the same bounds as G1. The same statement
holds pathwise for a random centered current after its common noise has
been removed at the polynomial-moment level.

No density, superposition path law, or identities for every smooth test
are assumed. Positivity of the actual probabilities and G4 are essential;
an arbitrary signed solution of a finite moment ODE is insufficient.

Write `E_t(x,v)=(x+tv,v)`. For a fixed final polynomial P of degree
at most n, `P_s=P composed with E_(T-s)` has zero material derivative.
Applying G3 to its square and integrating the scalar differential
inequality yields

    <mu_T,P^2>
      >=e^(-c_n T) P(E_T a_0)^2
       +c_0 integral_0^T e^[-c_n(T-s)]
          integral_(A_R)<mu_s,[P composed with E_(T-s)
                                      composed with tau_w]^2>nu(dw)ds,
    tau_w(a)=a+(0,w).                                (G5)

Every polynomial on the right still has degree at most n. Apply G5
once more to that polynomial at its earlier time, then retain the
nonnegative entrance term at the remaining earlier age. This gives

    <mu_T,P^2>
      >=c_0^2 e^(-c_n T)
        integral_(0<u<s<T) integral_(A_R x A_R)
          P(E_T a_0+((T-u)w_1+(T-s)w_2,w_1+w_2))^2
                                      nu(dw_1)nu(dw_2)du ds.   (G6)

This is a finite algebraic iteration of genuine moment inequalities.
It is not a claim that mu contains a positive two-jump path sublaw.

## G3. The two receiving insertions give a full-phase polynomial floor

Restrict u and s to small fixed-fraction time windows about T/4 and
3T/4. Restrict w_1 and w_2 to small balls about `+(3R/4)e_1` and
`-(3R/4)e_1`. All marks remain in A_R. The linear map from `(w_1,w_2)`
to the phase displacement in G6 has determinant `(s-u)^d` in absolute
value. Its kinetic spatial and velocity scales are TR and R.

Choose the time windows much narrower than the relative mark-ball
radii. Their image boxes then contain one common kinetic box of fixed
normalized size, centered at a fixed displacement of order `(TR,R)`
from `E_T a_0`. The mark densities on these balls are bounded below
by `c R^(-d-sigma)`, and `(s-u)` is comparable to T. Thus G6 bounds
from below a positive constant times

    e^(-C_n T/R^sigma) T^(2-d) R^(-2d-2sigma)
                    integral_(common kinetic box) P(a)^2 da.  (G7)

Finite-dimensional polynomial norm equivalence transfers this box
norm to the centered box

    B_(T,R)(E_Ta_0)
      ={a: |x-(E_Ta_0)_x|_infinity<TR,
            |v-(E_Ta_0)_v|_infinity<R}.

After dividing by its volume, the result is

    <mu_T,P^2>
       >=c_n theta^2 exp(-C_n theta)
                    average_(B_(T,R)(E_Ta_0)) P^2,
    theta=T/R^sigma.                                 (G8)

The positive constants depend only on the fixed degree, dimension,
order, and row bounds. The theta-squared factor and exponential loss
are retained. At the natural choice `R=T^(1/sigma)`, the box has spatial
scale `T^(1+1/sigma)` and velocity scale `T^(1/sigma)`.

In the normalized monomial coordinates of that box, G8 is a strictly
positive lower bound for the ENTIRE degree-n polynomial moment Gram
matrix. Taking the infimum over an added constant gives, for every
polynomial P,

    Var_(mu_T)(P)
      >=c_n theta^2 exp(-C_n theta)
                        Var_(uniform centered box)(P).        (G9)

Thus the covariance matrix of any fixed linearly independent family
of nonconstant polynomials of degree at most n is positive definite,
with its coefficient/basis normalization included explicitly. This is
stronger than the degree-one covariance assertion alone, but still
does not imply conditional velocity spread at an exact position.

The constants deteriorate with n. G8 is not a density lower bound and
cannot be applied to arbitrary measurable-set indicators. It is fully
compatible with measures having singular spatial marginals and with
the algebraic diagnostics in HCV.

## G4. A polynomial-growth version of the DMT cost

The finite moment premise can be approached without a full separating
Hilbert family. Fix an integer m>=2 and let Psi consist of all phase
monomials of degrees one through m. Add the native bounded label ell
as a separate feature. These physical features are unbounded, so the
bounded-feature version of DMT must be modified explicitly.

Use instead the transported convex cost

    q(t,a)=c[(1+|A_t a|^2)^(m+1)-1],
    A_t=A_0 exp(-tB),       c>0,                      (G10)

and define q^r by the same phase Moreau infimum with metric A_t.
Both Dq and Dq^r are zero. Jensen still gives

    K>=E_mu F,
    E_mu q<=K+q^r(t,z),
    (kappa/2)|E_mu Psi-H|^2<=K.                       (G11)

The phase cost now controls moments of order `2m+2`, uniformly in
kappa on a fixed K/center stop. Those moments make the polynomial
feature moments continuous under the needed weak compactness and
keep their squared jump increments uniformly integrable.

Only the bounded marks `|w|<R` act on q. Its polynomial derivative
bounds give

    |L_(k,<R)q(t,a)|<=C_(m,R)(1+q(t,a)).               (G12)

The Moreau cost is convex, so `L_(lambda_0,<R)q^r>=0`.
DMT's exact multiplier cancellation and original effective-support
gap therefore give the same form of source inequality

    G_ext K<=A_*+C_* K-Cost,                          (G13)

with constants independent of kappa. Cost retains the full original
birth B_0, all original `|w|>R` receiving F values, the residual
original support gap, and the synchronous candidate gap. No divergent
full-tail polynomial q operator has been introduced.

The source and noise characteristics of the polynomial target are
also bounded on a K/center stop. For `|w|<R`,

    |Delta_w Psi(a)|<=C_(m,R)(1+|a|^(m-1))|w|,
    |E_mu D Psi|+|E_mu L_(k,<R)Psi|<=C_(m,R)(1+E_mu q),
    integral |E_mu Delta_w Psi|^2nu(dw)
                                      <=C_(m,R)(1+E_mu q).     (G14)

For each fixed kappa, q dominates the polynomial multiplier term
`eta.Psi`. The effective support obstacle is coercive, and its genuine
support is in a finite ball. On a K/center stop one may use a bound of
the form `C[1+kappa^(1/(2m+4))]`. The classical source box is still
chosen AFTER that radius. The uniform conclusion is the weighted
moment estimate G11, not a radius independent of kappa.

These estimates extend the LOCAL source and tightness calculations of
SCR to the polynomial block. They do not identify an originally supplied
Borel row with SCR's changed smooth compatible row. Conditional exact-
original-row and constructed compatible-row scopes remain distinct.

## G5. Translation closure removes the finite physical jump ambiguity

For the complete degree-m monomial vector there are explicit polynomial
matrices and vectors T(w),c(w) such that

    Psi(a+(0,w))=T(w)Psi(a)+c(w).                      (G15)

Consequently every optimizing probability with the SAME unique moment
vector b has the SAME physical target increment

    d_mu(w)=[T(w)-I]b+c(w).                           (G16)

This conclusion is true even if the probability mu itself is not unique.
It is special to a family closed under translations; it is not true for
arbitrary bounded finite features. The native label's receiving increment
may still depend on the control index and must be retained accordingly.

Assume a tight controlled-law/occupation subsequence has been identified
as in DMT/SCR, with the genuine source rows preserved in the declared
scope. On a K/center stop G11 makes b-H tend to zero. In G16 the remaining
increment error has squared nu-integral at most `C_(m,R)|b-H|^2`,
since `T(w)-I=O(|w|)` on the bounded mark range. Hence the physical
target martingale passes to its UNIQUE moment increment. Drift terms
remain the genuine source-row occupation integrals; they are not
claimed to close as functions of b alone.

The resulting finite system reads, for every phase polynomial psi of
degree at most m,

    d<mu_t,psi>
       =<mu_t,D psi+L_(k_t,<R)psi>dt
          +integral_(|w|<R)<mu_(t-),Delta_w psi>
                                     [N-lambda_0 nu dt].        (G17)

Here mu_t can be the positive barycentric control occupation. All
limiting controls have the same moments through degree m, so choosing
or averaging such controls does not alter the displayed jump term.
The row-weighted occupation disintegrates to a row still in the same
ellipticity interval. The source identification and nonnegative-cost
passage remain the declared construction hypotheses; G15 alone is not
a proof of an arbitrary rough-row feedback limit.

Centering by the common kinetic center can now be done ENTIRELY within
this finite polynomial system, using the binomial formula. The centered
moments through degree m have no common-noise jumps and satisfy G4
with residual row `k-lambda_0>=lambda/2`. No assertion that the whole
probability jumps by translation is necessary for this finite statement.

With monomial entrance target Psi(a_0), the limiting entrance moments
through degree two force mu_0=delta_(a_0). Taking `m=2n` therefore
supplies the hypotheses of G8--G9 on every actual live positive-age
interval of the identified finite-moment limit. This obtains a genuine
polynomial covariance floor before proving the complete all-test
measure current of DMT.

## G6. The closure-order limitation

The covariance of features of degree at most n requires identities
through degree 2n in this argument. If ALL degree-2n moments are added
as penalized physical features, PCM's bound for ALL of their multipliers
would then require covariance through degree 2n, and this proof asks
for identities through degree 4n. Merely enlarging the penalty family
does not close that hierarchy.

Thus G8 can justify a specified finite low-degree covariance assertion,
and G15 makes its finite polynomial jump passage honest. It does not
automatically give the all-multiplier bound needed to apply PCM to the
entire enlarged family. Unpenalized higher-moment certificates, a
different finite coercivity argument, or a truly uniform growing-family
estimate would be an additional obligation.

No source-domain exit is erased, no full stable polynomial moment is
assumed, and no conditional velocity density is inferred. The original
far F receivers stay in G13. The principal next action is to audit the
finite square domination G3--G9 and the polynomial controlled-law
passage, then test whether the remaining multiplier hierarchy can be
closed without replacing an actual contact carrier by its phase mean.
