# FBL35 — One fixed stable center law pays both label-penalized envelopes

20 November 2026. Author: `/root/original_law`.
**Auxiliary common-law theorem; independent audit requested.**
The unrestricted target remains open.

Inputs read in full: OAC35
`ba7a51ce6a7c8c6ace436fb301994cddeb1bc58a`,
LSP35 `8b6facc10880fe5961a009ff10333741f638b430`,
and OLS35 `45b22e8f62932002479e0771cd2141f33fc4214b`.
This note replaces LSP's two potentially different compatible rows by
ONE explicit constant stable row. The exact price is the negative
velocity curvature of each envelope. All original receiver gaps and
original-label costs remain attached to their own genuine atoms.

## F1. Scope and penalty

Use LSP's global bounded classical pair F,ell and its full original-row
hypotheses L1, with kappa epsilon<=1/3. Write the material operator as

    D=partial_t+Bz dot grad_z,       Bz=(epsilon_0 v,0),
    epsilon_0 in {1,-1}.

There are N=2d+2 atom slots. Put

    lambda_*=lambda N^(-(sigma-1)_+),
    Lambda_*=Lambda N^((1-sigma)_+),
    ell_*=lambda_*/2.                                  (F1)

For each target i=0,1 use exactly LSP's variational value Gamma_i and
K_i=Gamma_i-q. The common transported penalty may be OAC's q, or the
following fixed large-radius version:

    q_L(t,z)=a L^2 [psi(A_t z/L)-psi(0)],
    psi(y)=sqrt(1+|y|^2)-log(1+sqrt(1+|y|^2)),
    A_t=A_0 exp(-tB),       a,L>0 fixed.                 (F2)

Its additive constant is immaterial. On a fixed time strip,

    Dq_L=0,
    |grad q_L|<=C aL,
    0<=D^2q_L<=(a/2) A_t^T A_t.                        (F3)

LSP's source and combined one-atom penalty calculations apply after
putting c=aL^2 and replacing its transported linear map by A_t/L.
Consequently, on a fixed sending compact U,

    P_q<=C_(U,L,a) [1+log(1+K_i/(aL^2))]               (F4)

with constants independent of kappa and the finite original stage.
Equivalently one may retain OAC's exact
C_U c[1+log(1+K_i/c)] form in the rescaled metric. No separate full
operator of q_L is taken when it diverges.

## F2. A uniform slope bound and full negative-curvature price

At each fixed stage, F and the mean-label penalty are bounded. The
effective domain of Gamma_i's conjugate is therefore the SAME open
ellipsoid as that of q_L. Every phase subgradient of Gamma_i belongs
to that ellipsoid, whence

    |grad Gamma_i|<=C aL,
    |grad K_i|<=C aL.                                  (F5)

These bounds are independent of kappa and of the bounded field's height.
They use the recession slope, not a finite-stage Hessian bound.

Convexity of Gamma_i, F3, and K_i>=0 give, for every full velocity mark,

    (delta_w^2 K_i)^-
       <=min(C a |w|^2, C aL |w|, 2K_i(t,z)).           (F6)

Define the full, nontruncated quantity

    N_i(t,z)=integral (delta_w^2 K_i(t,z))^-
                                      |w|^(-d-sigma)dw. (F7)

In particular, splitting the quadratic/height bound at
|w|=(K_i/a)^(1/2) gives

    N_i<=C a^(sigma/2) K_i^(1-sigma/2).                 (F8)

The zero-height case is obtained directly from F6. This bound is valid
for every 0<sigma<2 and is independent of L.

The linear recession bound improves the large-height estimate. With
h=K_i/(aL^2), scaling w=Lr in F6 yields

    N_i<=C a L^(2-sigma) n_sigma(h),                    (F9)

where one can take

    n_sigma(h)=integral_0^infinity
                    min(r^2,r,h) r^(-1-sigma)dr.

Fixed metric constants can be absorbed by rescaling the three
arguments. Direct splitting at r=1 and r=h shows

    n_sigma(h)<=C_sigma                         if sigma>1,
    n_1(h)<=C[1+log(1+h)]                       if sigma=1,
    n_sigma(h)<=C_sigma[1+h^(1-sigma)]           if sigma<1. (F10)

These are full-tail estimates. They do not use a fictitious finite
second moment of the stable measure. At fixed a,L, either F8 or
F9--10 is bounded above by a constant times 1+K_i.

## F3. The fixed-row scalar comparison retains the original cost

For any real r and any pulled coefficient
k_hat in [lambda_*,Lambda_*],

    ell_* r
       <=k_hat r-(lambda_*/2)|r|+Lambda_* r^-.          (F11)

For r>=0 use k_hat>=lambda_*; for r<0 use
k_hat<=Lambda_*. Pairing and integrating F11 gives

    L_(ell_*)K_i
       <=L_(k_hat)K_i-(lambda_*/4)A_(K_i)
                                      +(Lambda_*/2)N_i, (F12)

where A_(K_i)=integral |delta_w^2 K_i|nu(dw).

For every optimal original array, LSP's exact source calculation now
therefore gives

    D_flow K_i+L_(ell_*)K_i
       <=A+kappa a_label+P_q+(Lambda_*/2)N_i
             -(1/2)sum_l theta_l B(a_l)
             -lambda sum_l integral G_l nu
             -(lambda_*/4)A_(K_i).                     (F13)

The symbol a_label is LSP's original label source allowance; it is
distinct from the curvature coefficient a in F2. The two occurrences
must not be confused.

Let c_i(t,z) be LSP's minimum original-array cost

    c_i=min_(mu optimal) [
             (1/2)sum_l theta_l B(a_l)
                         +lambda sum_l integral G_l nu]. (F14)

Taking this minimum in F13 retains a Borel minimizing genuine array
for the original birth and every literal original receiving gap.
No source or receiving row has been replaced inside those terms.

## F4. The SAME actual process and the simultaneous ledger

Take one symmetric stable velocity process with constant row ell_*,
and its kinetic position integral X'=epsilon_0 V. This explicit law
does not depend on i, kappa, the original stage, or the original rough
coefficient field. Give it any prescribed compact initial law.

For every bounded honest stop tau whose sending centers lie in U,
the SAME process satisfies, separately for i=0 and i=1,

    E K_i(tau,Z_tau)
      +E integral_0^tau [
                    c_i+(lambda_*/4)A_(K_i)]dt
       <=E K_i(0,Z_0)
          +E integral_0^tau [
                  A+kappa a_label+P_bound(K_i)
                               +(Lambda_*/2)N_bound(K_i)]dt. (F15)

Here P_bound is F4 (or its exact OAC form), and N_bound can be F8
or F9--10. Summing F15 gives one simultaneous ledger on the same
probability space and same physical center path. The terminal values
are the actual post-jump K_i values, including a jump exit.

For completeness, F15 does not require a new rough-row existence
argument. Start with the constant-row finite-annulus processes. The
one-atom identity still has the original omitted region
|w|<=r/theta_l; the fixed-stage OAC/LSP omission estimate tends to zero.
Apply F11 on the retained center marks, keep each nonnegative gap
above a second fixed center cutoff, and bound the retained negative
curvature by the FULL N_bound. The original combined q penalty has
the same nonnegative full-tail majorants as before.

The constant-row processes converge to the explicit stable process.
Use the same fixed-stage global upper localization and conditional
Fatou argument as OAC/LSP. Both potentials and both lower
semicontinuous costs can be passed along the SAME subsequence; there
are only two. This proves the two conditional supermartingales and
then F15 by optional stopping. No convergence of first-exit times is
assumed.

At fixed a,L,U,T, the right source in F15 is bounded by

    A+kappa a_label+C_0+C_1 K_i.

Hence a Gronwall bound and its stopped maximal version control both
heights and both integrated original costs by

    C_[U,T,a,L] [
          E K_0(0,Z_0)+E K_1(0,Z_0)
                     +(A+kappa a_label+1)T].            (F16)

The expression is uniform in kappa and the original stage whenever
both initial costs and kappa a_label are uniform. A pure-i mean
representation pays its own initial cost exactly as in LSP.
Uniform pure representations for BOTH labels at one chosen center
are an additional honest initialization input, not a consequence of
the fixed-row comparison alone.

## F5. Two marked original receiver lifts of the common center jumps

At every jump u of this ONE center process, attach for each i its
own original-array index with the probabilities

    pi_l^i=
       (theta_l^i)^sigma k(t,a_l^i,u/theta_l^i)
                                   /k_hat_i(t,z,u).      (F17)

The two auxiliary marks can be drawn conditionally independently,
or with any declared coupling. They refer to different original
arrays but the SAME center jump and post-jump center. Each index is
then lifted to its actual original velocity mark u/theta_l^i.

The row ratio is now ell_*/k_hat_i<=ell_*/lambda_*.
Positive compensation and F15 prove the same original receiver
gap, candidate-label, and reselection bounds as LSP:

    E sum G_selected^i<=C budget,
    E sum |d_selected^i|^2<=C epsilon budget,
    E sum |S_selected^i|^2<=C budget/kappa,
    E sum |Delta b_i|^2
                          <=C(epsilon+1/kappa)budget.   (F18)

All jumps up to a true exit are retained. The square gap bound is
the SAME literal receiving strong-convexity inequality LSP L17.
No original pointwise label increment is substituted for reselection.

The pointwise height penalty also gives, on this common law,

    E |b_i(t wedge tau,Z_(t wedge tau))-i|^2
                                     <=C budget/kappa, (F19)

and its maximal-probability version. Thus the differing compatible
rows are no longer an obstacle to a simultaneous actual-law ledger.

## F6. The remaining distinction and the long-time scale

This theorem supplies one honest uniformly stable law and two honest
original receiver lifts. It does NOT say b_0=b_1 or identify their
genuine atom distributions. At the same center one distribution may
have nearly pure label zero and the other nearly pure label one.
A common barycenter does not identify the original spatial positions.

The fixed-row law also does not by itself remove LTL35's physical
long-time scaling. If one chooses a time-dependent spreading scale,
the coefficients a,L and transported metric in F8--F16 must be tracked.
In particular the reference stable position spread remains
T^(1+1/sigma), and a full original receiving annulus at velocity scale
T^(1/sigma) still has rate T^(-1). A small long-time average native
curvature is not converted into an unscaled communication lower bound
by declaring the reference row fixed.

A useful next action is to combine F15--F18 with a separately proved
kappa-uniform native compactness/initial-witness theorem, and then
seek actual center-to-original-atom phase or receiving fidelity.
The two different-row obstruction has been removed, while the
different-representation obstruction is preserved exactly.
