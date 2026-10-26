# A cell-count-independent signed quantile budget with explicit regularization cost

Date: 2026-10-25. Author: `/root/phase_selection`.
Status: complete auxiliary candidate, author checked; independent review pending.
The positive result is uniform in the number of quantile cells. Its cost
is C T/h at fixed regularization h, or logarithmic for an aging h. The
limit retaining arbitrary fine spatial information is not paid here.

Dependencies: GPA/PSM/PMS and the smooth quantile identity QLP1 in
`quantile_log_phase_flux_20261025c.md`. Constants below may depend on
the fixed structural N, integer beta>=2, and kernel parameters, but
not on the partition, initial law subject to its stated moment bound,
or actual approximation parameter.

The admissible parameters are exactly the GPA/PMS regime: beta is an
integer at least 2; the tail-map slopes ell,L satisfy their structural
bounds; N is chosen so that ell^2(N-2)>=2(beta+2)L^2; and kappa in C_h
is chosen sufficiently small to satisfy GPA3's absorption inequality.
In particular both the coupled GPA barrier and the integer-beta convex
transfer are available. QRB does not claim the averaged upper sign
outside this regime.

Every quantile-flux conclusion retains QLP's smooth conserved-law domain,
positive moving-boundary densities, and all selected-parent face terms.
Uniform constants in actual approximation parameters do not by themselves
justify passing this moving-quantile identity to a rough limiting law.

## QRB1. A relative lower generator bound at every configuration

Write a=2/sigma and use exactly the PSM Gram matrix C_h, with 0<h<=1.
For the N-coordinate independent generator G=sum_i(T_i+L_i),

    G F_h >= -(C/h) F_h                              (QRB1.1)

pointwise for every configuration. This is a lower bound, compatible
with the fact that a pointwise upper sign for this independent generator
is generally unavailable. It needs only the upper stable bound and
increment evenness, in addition to the explicit test matrix.

Here are the estimates proving QRB1.1. With Z=det(S+C_h), M_x=A+c_h,
Q and W as in GPA2, put eta=M_x/Z. The completed-square representation
gives

    |grad_V log F_h|^2<=beta^2 eta,
    ||D_V^2 F_h||/F_h<=C_beta eta,
    eta<=C h^(-2/sigma).                             (QRB1.2)

For example grad_V logF_h=-beta(M_x/Z)QW, and
|QW|^2<=W^TQW<=Z/M_x. Hessian differentiation gives the second bound.
All estimates are global in X,V. They hold for every one-block derivative
as well as the full velocity derivative.

Split the even jump integral at r_h=h^(1/sigma). For |w|<=r_h, the
log-gradient bound compares F_h along the segment to its base value by
a structural constant. Taylor's formula and QRB1.2 then bound the
negative centered difference by C h^(-2/sigma)|w|^2 F_h. For |w|>r_h,
nonnegativity gives a negative centered difference of size at most 2F_h.
The upper stable bound yields

    L_i F_h >=-C[ h^(-2/sigma)r_h^(2-sigma)
                                  +r_h^(-sigma)]F_h
             >=-(C/h)F_h.                            (QRB1.3)

For transport, write C_h=kappa h^a D_h C_* D_h with
D_h=diag(h,1) and a fixed positive definite C_*. Then

    C_h'=kappa h^(a-1)D_h B_*D_h,
    B_*=a C_*+E C_*+C_* E, E=diag(1,0).

PSM1 gives B_*>0. Since C_*>0, B_*<=M_a C_* for a finite structural
constant M_a, and hence C_h'<=(M_a/h)C_h. Therefore

    |partial_h logF_h|
       <=(beta/2)tr[(S+C_h)^(-1)C_h']<=C/h.

The GPA identity (T-partial_h)logF_h=(beta/2)g(h)eta and
g(h)eta<=C/h gives |T F_h|<=C F_h/h. Combining with QRB1.3 proves
QRB1.1. In particular the bound does not require compact velocity support.

For any probability posterior nu, PMS's averaged upper sign and QRB1.1
give the two-sided normalized statement

    -C/h <= [int G F_h dnu^N]/[int F_h dnu^N] <=0.     (QRB1.4)

Only the upper inequality uses the integer-beta convex-transfer scope.

## QRB2. Log-energy endpoints need only a global log moment

For a finite quantile partition of fixed total selected mass at most one,
use the notation Lcal_h=sum_j p_j logE_j from QLP1. Since
F_h<=det(C_h)^(-beta/2),

    Lcal_h <=C+beta(1+2/sigma)log(1/h), 0<h<=1.       (QRB2.1)

For the lower bound, tr S<=sum_i |z_i|^2 and C_h<=C_1 in positive
order. The two-by-two determinant bound gives

    logF_h(S)>=-C-beta sum_i log(1+|z_i|^2).

Jensen's inequality log E F_h>=E logF_h, followed by summation of the
posterior masses, proves

    Lcal_h>=-C-C int log(1+|x|^2+|v|^2)rho(t,x,v)dx dv. (QRB2.2)

There is no division by a small cell mass in the final right side.
This remains valid with arbitrarily many cells and very uneven cell masses.

Actual globally stable reference laws with bounded initial phase points
have uniform log moments on bounded time intervals. One elementary
justification is the maximal tail estimate

    P(sup_(r<=T)|V_r-V_0|>R)<=C T R^(-sigma),          (QRB2.3)

for sufficiently large R, with the right side capped at one. Jumps larger
than a structural multiple of R have rate at most C R^(-sigma). The
remaining symmetrically compensated martingale has quadratic variation
at most C T R^(2-sigma); the L2 maximal inequality bounds its excursion
probability by C T R^(-sigma). Increment evenness removes the finite-band
compensation drift. This argument is valid for predictable state-dependent
coefficients with the same upper bound. Integrating the tail gives every
maximal moment of order p<sigma. Finally
sup_(r<=T)|X_r|<=|X_0|+T sup_(r<=T)|V_r|, which pays the spatial log moment.

Thus QRB2 does not rely on compact support persisting under a full stable
evolution. For more general initial laws one retains the displayed log
moment hypothesis or the corresponding maximal-moment bound explicitly.

## QRB3. Fixed-h signed face budget, independent of the number of cells

Assume the smooth quantile identity QLP1.5 is valid on [0,T], with
constant h in (0,1]. Put Rcal_h=sum_b R_b, retaining outer selected
parent faces whenever the selected partition is not the whole law.
Then exactly

    int_0^T Rcal_h dt
       =Lcal_h(T)-Lcal_h(0)
                      -int_0^T sum_j p_j A_j/E_j dt.  (QRB3.1)

QRB1.4 and QRB2 imply

    int_0^T Rcal_h dt
       <=C[1+log(1/h)+M_0+T/h],                     (QRB3.2)
    int_0^T Rcal_h dt
       >=-C[1+log(1/h)+M_T],                        (QRB3.3)

where M_t=int log(1+|x|^2+|v|^2)rho_t. These constants are independent
of the number and masses of quantile cells. Under QRB2.3 the moments
are uniformly bounded on the actual reference family.

The upper bound is the orientation relevant to negative inverse-energy
collision dissipation. Its T/h term is retained. The lower bound does
not remove that upper-bound obligation by changing its sign.

## QRB4. Aging regularizers and the exact surviving cost

Let h(t) be a deterministic positive C1 regularization, with h(t)<=1.
Differentiation now gives the exact identity

    Lcal_(h(t))'
      =sum_j p_j A_j/E_j + Rcal_(h(t))
                  +h'(t) sum_j p_j (partial_h E_j)/E_j. (QRB4.1)

PSM1 and QRB1 imply

    -C/h <=(partial_h E_j)/E_j<=0.                   (QRB4.2)

If h(t)=h_0+t on a time interval with h_0+T<=1, then both the averaged
generator and the regularizer derivative are nonpositive. This is a
genuine combined sign, not an equality replacement. Rearrangement and
the relative bounds give

    int_0^T Rcal_(h_0+t) dt
       <= C[1+M_0+log(1/(h_0+T))
                            +log((h_0+T)/h_0)].     (QRB4.3)

The same estimate holds after a fixed birth time by shifting t. It
replaces the crude T/h_0 bound by a logarithmic age cost. It does not
give the original unregularized face flux: as h_0 decreases to zero,
the test at a fixed positive physical age retains h=t, rather than
approaching h=0. Selecting new spatial groups creates new birth times
and must pay their new near-birth costs.

For a decreasing remaining-time regularizer h(t)=H-t, the exact combined
operator is G F_h-partial_h F_h. GPA's convex transfer gives a favorable
averaged upper sign for this expression too. That sign alone does not
bound its negative magnitude uniformly as h approaches zero. Using
QRB1--2 still permits a C/h loss, whose integral diverges logarithmically
at the terminal endpoint. No cancellation of that magnitude is asserted.

## QRB5. What summable mixtures do and do not establish

One may take a fixed nonnegative weighted mixture of the valid fixed-h
budgets whenever Tonelli or absolute integrability justifies it. For
weights w_n and h_n decreasing to zero, QRB3 gives a finite uniform upper
cost if

    sum_n w_n[1+|log h_n|+T/h_n]<infinity.             (QRB5.1)

This proves a weighted signed estimate. It does not imply an estimate
for the unweighted h->0 flux; a positive weight of arbitrarily small
size on the fine levels cannot be discarded from the conclusion.
In particular, this calculation supplies no regularization-uniform
projected-density coercivity or summable spatial-reselection charge.

The positive advance is a rigorously quantified signed integrated
quantile budget uniform in cell count, together with the exact aging
sign and logarithmic age cost. The unresolved step is to retain enough
fine-scale local-posterior information while cancelling or paying that
remaining physical-time regularization cost.
