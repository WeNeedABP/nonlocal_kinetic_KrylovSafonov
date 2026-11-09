# Relative velocity curvature pays an original off-contact receiver fan

Date: 2026-11-08. Author: /root/paired_trace.
Abbreviation: RVA. Status: **WRITTEN PROPER-CLASS FINITE-LOCUS THEOREM; independent audit requested.**

The exact unrestricted target remains unresolved. This note pays the negative fan cost isolated by BFD under a quantitative relative velocity-shape assumption. The velocity curvature may depend arbitrarily on (t,x) and its size may diverge with the native profile height. No uniform curvature-height bound, affine-tilt structure, convex proximal objective or selected-law density is assumed. The relative shape assumption is additional; the original source has not been shown to imply it.

## 1. Exact hypothesis

Use all of BFD's original full-row, positivity, classical compact, essential source, seed and fixed-geometry assumptions. In particular, d>=1, 0<sigma<2, 0<T_0<T, source velocities lie in B_V, R>V+r, and

    (T_v+L_k)h<=S,             h>=0 on the full tails.  (RVA1)

At each required (t,x), define the ORIGINAL receiving mass

    M(t,x)=int_(B_r) h(t,x,u)du.                       (RVA2)

Assume that one fixed K<infinity satisfies

    D_v^2 h(t,x,u) >= -K M(t,x) I
             for every |u|<=V+R.                     (RVA3)

The inequality is in the quadratic-form sense. It is required on the entire displayed receiving ball, not merely at a selected velocity or at a point in B_r. The spatial and time variables can vary freely within the actual source region. There is NO uniform upper bound assumed for M(t,x) or for the positive part of the velocity Hessian.

All constants below retain K and the fixed receiving geometry. For a native application these constants must be uniform in the native index and in the final small parameter. Choosing K after observing that index does not satisfy the hypothesis.

## 2. A pointwise absorption inequality

Suppress (t,x), let |v|<=V, and set H=h(v)>=0. Let

    P_R(v)=int_(0<|w|<=R)(delta_w^2 h(v))_+ nu(dw),
    N_R(v)=int_(0<|w|<=R)(delta_w^2 h(v))_- nu(dw),
    nu(dw)=|w|^(-d-sigma)dw.

Every segment from v-w to v+w stays in B_(V+R). Taylor's formula and RVA3 give

    delta_w^2 h(v)>=-K M |w|^2.

Full nonnegativity separately gives delta_w^2 h(v)>=-2H. Thus

    N_R(v)<=int_Rd min{K M |w|^2,2H}nu(dw)
            =C_(d,sigma) K^q M^q H^(1-q),
    q=sigma/2 in (0,1),
    C_(d,sigma)=|S^(d-1)| 2^(1-q)
                             [1/(2-sigma)+1/sigma].   (RVA4)

The integral on the right extends a nonnegative upper bound beyond R; it does not modify the original operator. If K M=0 or H=0, the asserted zero negative curvature follows directly and the limiting formula is valid.

For eta>0, Young's inequality gives

    N_R(v)<=eta M+D_eta H,
    D_eta=(1-q)q^(q/(1-q))
          [C_(d,sigma)K^q]^(1/(1-q))
                              eta^(-q/(1-q)).         (RVA5)

This constant is obtained by maximizing A z^q-eta z over z>=0 with A=C_(d,sigma)K^q. It is allowed to vanish when K=0.

The original receiving identity from BFD12 is

    M<=R^(d+sigma)P_R(v)+2|B_r|H.                      (RVA6)

For completeness, for u in B_r set w=u-v. Since |w|<R and the reflected receiver is nonnegative,

    h(u)<= (delta_w^2 h(v))_+ +2H.

Integration in u proves RVA6. No source-row symmetry is used.

Choose eta=epsilon R^(-d-sigma) in RVA5 and then apply RVA6. For every epsilon>0,

    N_R(v)<=epsilon P_R(v)+C_epsilon h(v),             (RVA7)
    C_epsilon=2|B_r|epsilon R^(-d-sigma)
                            +D_(epsilon R^(-d-sigma)).

This is the needed absorption. A bound N_R<=C h alone is not asserted; the positive receiving curvature is essential in the argument.

## 3. Absorb into the original essential source

BFD's finite-radius trace passage proves, at every prescribed classical source point,

    (T_v-beta_R)h +(lambda/2)P_R
                              <=S+(Lambda/2)N_R,
    beta_R=Lambda |S^(d-1)|R^(-sigma)/sigma.            (RVA8)

Its proof uses the actual full original source almost everywhere, bounds the entire negative far tail by beta_R h using positivity, and extends only the finite-radius continuous inequality. It does not evaluate an exceptional rough source on a zero-volume fan.

Set

    epsilon=lambda/(2Lambda),
    gamma=beta_R+(Lambda/2)C_epsilon.

Combining RVA7--8 yields

    T_v h +(lambda/4)P_R <= S+gamma h.                 (RVA9)

No lower original source bound is required for this proper-class implication.

Let x_0 be an initial anchor and H^0=int_(B_V)h(0,x_0,v)dv. Along the SAME ORIGINAL straight receiver fan x=x_0+t v, integration of exp(-gamma t) times RVA9 gives

    sup_(0<=t<=T) int_(B_V)h(t,x_0+t v,v)dv
                 <=exp(gamma T)[H^0+S T |B_V|],       (RVA10)

    int_0^T int_(B_V)P_R(t,x_0+t v,v)dv dt
          <=(4/lambda)exp(gamma T)[H^0+S T |B_V|].     (RVA11)

The negative fan cost is now also paid, by RVA7:

    int_0^T int_(B_V)N_R(t,x_0+t v,v)dv dt
      <=exp(gamma T)[4epsilon/lambda+C_epsilon T]
                                      [H^0+S T |B_V|]. (RVA12)

These are deterministic integrals over the original fan. No actual-law budget has been moved to a different measure; the cost was bounded directly by the original source and the relative shape assumption.

## 4. Common receiving-cylinder coverage and paired contradiction

Use BFD's common geometry: |x_i|<=M_0, V>(J+M_0)/T_0, E=(T_0,T) x B_J and Delta=T-T_0. At every (t,x) in E, the receiver v_i=(x-x_i)/t belongs to B_V. BFD12--13, now with RVA10--11, prove

    int_E int_(B_r)h_i(t,x,u)du dx dt
                        <=C_RVA [H_i^0+S T |B_V|],

    C_RVA=T^d exp(gamma T)
                  [4R^(d+sigma)/lambda+2|B_r|Delta]. (RVA13)

Thus, if two such nonnegative original profiles satisfy

    h_0+h_1>=alpha^(-1) on E x B_r,

then

    Delta |B_J| |B_r| /alpha
       <=C_RVA [H_0^0+H_1^0+2S T |B_V|].             (RVA14)

A native family with common fixed geometry, source, initial means and K cannot satisfy these assumptions as alpha tends to zero. This is a completed finite-locus contradiction in the stated additional class, in every dimension and for every 0<sigma<2.

The conclusion is an integrated ORIGINAL receiving bound. It is not AFC's pointwise finite-height bound throughout a spatial box, and it does not require an endpoint-map theorem. As in BFD, all spatial fans remain in an actual source region and the full nonnegative receiving tails are retained.

## 5. Fixed finite velocity-rank classes satisfy RVA3

Let psi_1,...,psi_m be fixed real-valued functions, C^2 on B_(V+R). Assume their restrictions to B_r are linearly independent. Consider any classical field of the form

    h(t,x,v)=sum_(j=1)^m a_j(t,x)psi_j(v),             (RVA15)

which is nonnegative on the full receiving domain and satisfies the original full-tail/source assumptions. The coefficients can depend arbitrarily on (t,x); neither their derivatives nor their sizes are assumed uniformly bounded.

Finite-dimensional norm equivalence on the fixed velocity space gives

    |a|<=C_shape ||sum a_j psi_j||_(L1(B_r)).

Since h>=0, the norm on the right is exactly M(t,x). Therefore

    sup_(|u|<=V+R)||D_v^2 h(t,x,u)||
       <=C_shape [sum_j sup_(B_(V+R))||D^2 psi_j||] M(t,x).

This proves RVA3 with a fixed K depending only on the chosen velocity space and radii. If M=0, injectivity on B_r forces all coefficients to vanish, so there is no normalization degeneracy.

A concrete full-tail-admissible example is a fixed finite family consisting of 1 and compactly cut off velocity monomials, with the cutoff equal to one on the entire stated receiving ball. Their restrictions include the corresponding independent polynomials on B_r, and every resulting profile is bounded in the remote velocity tail. Restrict the coefficient fields to those making h globally nonnegative. This permits x-dependent and t-dependent velocity curvature beyond affine tilts. Every source row may still be arbitrary measurable and increment-even.

No finite-rank representation, fixed rank, or uniform norm-equivalence constant is claimed for the unrestricted native profiles.

## 6. Equivalent compact-shape formulation

There is also a direct qualitative compactness version. Normalize any nonzero receiving shape f by int_(B_r)f=1. Suppose all normalized shapes lie in one compact subset of C^2 on the closed B_(V+R), and are nonnegative there. Let v range over the closed B_V. Then, uniformly over the shapes and source receivers, for every epsilon>0 there is a finite C_epsilon with

    N_R[f](v)<=epsilon P_R[f](v)+C_epsilon f(v).        (RVA16)

One proof uses the resulting uniform lower Hessian bound and Sections 2--3. A direct proof also clarifies the role of normalization. If RVA16 failed, take normalized f_n and v_n with

    N_R[f_n](v_n)>epsilon P_R[f_n](v_n)+n f_n(v_n).

The curvature integrals are uniformly bounded and continuous under C^2 convergence. A subsequence therefore has f_n->f, v_n->v and f(v)=0. Nonnegativity gives N_R[f](v)=0. The fixed receiving normalization and R>V+r give

    P_R[f](v)>=R^(-d-sigma)int_(B_r)f=R^(-d-sigma)>0.

This contradicts the displayed strict inequality in the limit. Normalization on a receiving set that the source's finite increment ball actually reaches is indispensable; compactness after a norm that may vanish on that set would not justify this proof.

## 7. Scope and next obligation

RVA3/RVA16 prevent rapidly changing normalized velocity shapes at off-contact receivers. They are not consequences of classical smoothness at each finite index. Uniformity is the mathematical content of the extra assumption. For instance, positive fixed-height oscillations 1+cos(nv) have increasingly large negative curvature at their maxima; neither their normalized C^2 shapes nor the constants in RVA7 are uniform. That simple example is a shape calibration, not a source-compatible target counterexample.

The input BFD is `ballistic_receiver_fan_negative_curvature_debit.md`, frozen blob `3dd64119a0eeee9748fd4d15459f6ac83d0ea616`. Its essential-source passage and full-tail/limit-order conventions are retained. The affine comparison is AFC, `paired_source_affine_tilt_finite_height_coverage.md`, blob `448f81212a4e3f201162317d8f4ff76edb663301`.

NEXT EXECUTABLE OBLIGATION: derive a suitable absorption on the original native fan, possibly only after integrating in time or with a paid signed error, from the actual paired source. A lower-Hessian bound only at an actual proximal contact does not imply RVA3 at the off-contact fan sources. The native pair has not been shown to have a compact normalized velocity-shape family.

No historical source or shared navigation file was modified.
