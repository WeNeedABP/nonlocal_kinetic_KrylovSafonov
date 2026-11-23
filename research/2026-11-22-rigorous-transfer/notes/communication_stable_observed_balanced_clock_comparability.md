# Stable observation compares the actual balanced phase clocks

Date: 22 November 2026. Author: `/root/original_communication`.
Identifier: **CBC35**.
Status: **proved actual-measure comparison and matrix-carrier reduction;
independent audit requested**.

At the implementation scale of the independent Poisson balanced law,
one stable velocity observation makes its actual whole operational
occupation dominated by its actual physical occupation. The constant
is structural. The converse residual comparison retains exactly the
single true auxiliary-exit continuation error. In particular, the sum
of the physical and residual small-mark second-moment measures can be
represented by one uniformly elliptic matrix relative to the observed
PHYSICAL carrier. No transport commutator or posterior-current term is
discarded in this statement.

## 1. Actual measures and the exact virtual identity

Use IPB35,
`communication_independent_poisson_balanced_full_native_law.md`, exact
**8de427d5326bea10958946dce12d203798c73ef0**, audited at
**29520e2030ec3b64091fafabbf7681af60e7ffd1**. Let n_I be its physical
occupation with held forthcoming residual index I, n=sum_I n_I, and
a_I the actual residual occupation with held row b_I. Set a=sum_I a_I
and m=n+a. Physical pieces have constant-c stable kinetic generator;
residual pieces freeze calendar time and X and use their held constant
velocity row for a fresh independent Exp(mean h) duration. The whole
experiment stops at the first true exit or calendar horizon, retaining
the actual terminal receiver.

There are two scopes for the statements below:

* 0<sigma<2 with even held rows eta0<=b_I(w)=b_I(-w)<=M, as in IPB;
* 0<sigma<1 with possibly non-even held rows eta0<=b_I<=M, using the
  LITERAL UNCOMPENSATED convention of SRA35/SBV35 and no added drift.

The original PDE row is still increment-even in both cases. The second
scope has the stronger first-variation resources of SRA35,
`challenge_subcritical_reference_smoothing_and_full_action.md`, exact
**7bb36801d9c3e9dd3dbc42bdb0b8752a20781524**, independently audited at
**cfe6e89c6bf84b0a80438e5c1df66bfe1da115f8**.

For a held row b let P_s^b be its full translation-invariant velocity
semigroup and R_h^b=(1/h)int_0^infinity exp(-s/h)P_s^b ds its probability
resolvent. BVO35,
`communication_balanced_base_clock_and_velocity_observer_domination.md`,
exact **72ae0e9d9b54803536b6d2fecfb458e43e7f9c50**, audited at
**79ec25bf9fa1bf67ceb784c51c516ab102fea65f**, gives the EXACT identity

    a_tilde=sum_I (R_h^I)^*n_I=a+e,
    e>=0,     e_bar=h kappa,     ||e||=h p_a.        (C1)

Here kappa is the BASE law of the single true auxiliary termination,
p_a its probability, and the overbar projects onto (t,x). The virtual
continuation in a_tilde uses the SAME held row after that termination
until its independent exponential observation. It supplies no source
equation at those virtual states. The counting and memorylessness proof
of C1 is unchanged in the subcritical non-even scope; SRA explicitly
established that extension.

Let S_h be convolution in velocity with the isotropic stable heat
probability of exponent sigma at time h and a fixed positive structural
amplitude. It fixes t and x. Put r=h^(1/sigma). All convolutions below
are in velocity only. Constants may depend on d,sigma,c,eta0,M and this
fixed amplitude, and never on the classical stage, h, I or n_I.

## 2. Uniform constant-row kernel facts

Write q_r(y)=C_(d,sigma) r^(-d)(1+|y|/r)^(-d-sigma), normalized to have
integral one. In either scope from Section 1, the held heat densities
satisfy the uniform global comparison

    p_s^b(y) asymp q_(s^(1/sigma))(y).                (C2)

For the subcritical non-even scope this is exactly SRA35 S14, with its
full proof. Here is the extension needed for even rows at every sigma.
Split off an isotropic eta0/2 stable process. For the remaining even
row split marks at r_s=s^(1/sigma). The centered small-mark process has
uniform exponential moments at the normalized scale: for every fixed
vector theta,

    E exp(theta.Z_small/r_s)
      =exp{s int_(|w|<=r_s)
                  [cosh(theta.w/r_s)-1] b_rem(w)nu(dw)}<=C_theta.

The integral is finite for sigma<2. Summing coordinate bounds yields
all fixed polynomial moments of |Z_small|/r_s, uniformly. The marks
outside r_s form a compound Poisson law of bounded intensity whose
one-jump density is bounded by C q_(r_s). The isotropic floor density
is comparable with q_(r_s). Its polynomial translation ratio and the
small-mark moment bounds preserve its upper comparison after the
small jumps; the convolution inequality q_r*q_r<=C q_r and the Poisson
series preserve it after the large jumps. For the lower comparison,
the remaining full even process lies in B_(L r_s) with probability at
least one half for a structural L, by its stable maximal bound.
Convolving the floor on this event gives the lower bound in C2.
Every mark and full tail remains present.

The following elementary two-scale inequality will suffice:

    q_r*q_R <= C q_max(r,R).                         (C3)

If |y|<=2 max(r,R), bound the convolution by the supremum of the
broader density. Outside that ball, split its convolution integral
according to |z|<=|y|/2 or |y-z|<=|y|/2, enlarging either piece if
needed. On each piece the density evaluated far from zero has its
polynomial tail; the other has total integral one. The resulting
bound is C(r^sigma+R^sigma)|y|^(-d-sigma), bounded by the right of C3.

Because q_R<=max(1,(R/r)^sigma)q_r whenever R>=r (and the displayed
factor is only needed in that case), C2--C3 and exponential integration
give

    S_h*R_h^b <= C S_h.                              (C4)

More explicitly, with u=s/h, the convolution integrand is at most
C max(1,u) q_r, and int_0^infinity e^(-u)max(1,u)du is finite. For the
lower bound, restrict u to [1,2]. C2 then gives p_(hu)^b>=c q_r and
q_r*q_r>=c' q_r, the latter by restricting one convolution variable
to B_r. The same restriction without S_h also gives the third bound:

    S_h*R_h^b >= c S_h,
    S_h <= C R_h^b.                                 (C5)

Thus C4--C5 hold globally as density inequalities, not merely on a
fixed ball. They do not require any rough phase-dependent heat kernel.

## 3. Actual physical fraction after stable observation

Define the actual observed measures and the explicit observed error

    u=S_h^*n,     v=S_h^*a,     epsilon=S_h^*e.

The same-clock, same-base comparison is

    c u <= v+epsilon <= C u.                        (C6)

Indeed apply C4--C5 separately to each n_I in C1, then sum I. No
conditional disintegration is changed in this step, and the latent
held row remains exactly the one used by the actual residual piece.
Moreover

    epsilon>=0,     epsilon_bar=h kappa,
    ||epsilon||=h p_a.                              (C7)

In particular the ACTUAL whole observed carrier obeys

    u <= S_h^*m=u+v <= (1+C)u.                      (C8)

Consequently its physical fraction du/d(S_h^*m) exists and is at least
1/(1+C) almost everywhere. This conclusion needs NO error subtraction:
the upper inequality v<=C u follows directly from C6 and epsilon>=0.
The lower residual fraction needs epsilon explicitly. For example,
away from the set where d epsilon/du>c/2 it is at least c/2 relative
to u. C6 ensures epsilon<<u, and the exceptional set has u-mass at
most 2h p_a/c. There is no assertion about the UNSMOOTHED full-phase
fraction dn/d(n+a).

All formulas commute with restriction to any Borel set of the BASE
(t,x), including an interior calendar interval. They hold separately
for either initial population and for their sum, with the corresponding
honest terminal error. They do not assert that the two populations
have the same effective conditional row after the latent I is removed.

## 4. Both observed carriers retain the original source payment

The last bound of C5 applied to C1 gives

    u<=C(a+e).

Combining it with v<=C u gives

    S_h^*m<=C(a+e).                                 (C9)

Thus for every nonnegative original Borel observable Phi supported in
a legal source compact K and bounded there by B_K,

    int Phi d(S_h^*m)
         <=C int Phi da + C B_K h p_a.               (C10)

The first term is the ORIGINAL observable at actual source-paid
auxiliary states. The second is exactly a bound on the virtual error
inside K; no source hypothesis is imposed outside K. This pays all
unscaled original action quantities supplied by IPB, or the stronger
first-increment quantities in the subcritical scope, under BOTH
observed actual carriers. For native G it pays their O(alpha) action
and energy after the legal fixed-stage choice h B_K=o(alpha).

This is one actual implementation-scale observer, not a uniform
positive-width observation. In particular it does not remove the
classical-stage-before-h order, whose necessity for one-height/source
data is independently demonstrated by UBM35.

## 5. One physical carrier for the full small-mark matrix

Fix 0<delta<=1 and put ell=delta r. At every physical source use the
constant matrix

    A_c,ell=(c/2)int_(|w|<=ell) w tensor w nu(dw),

and on a residual piece with held row b_I use

    A_I,ell=(1/2)int_(|w|<=ell)w tensor w b_I(w)nu(dw).

These are finite, positive definite, and lie between structural
positive multiples of ell^(2-sigma) Id. Define the actual observed
matrix measure

    Q_ell=S_h^*[A_c,ell n + sum_I A_I,ell a_I].       (C11)

It keeps the original held-row locations before observation. Positivity,
the physical lower bound, the row upper bound and C8 imply

    c_* ell^(2-sigma) u Id
       <= Q_ell <= C_* ell^(2-sigma)u Id.            (C12)

Therefore Q_ell is absolutely continuous with respect to the single
PHYSICAL observed carrier u, and its actual quotient

    B_ell=dQ_ell/du

obeys the same ellipticity bounds. This is an algebraic quotient of
the displayed actual matrix measure, not a coefficient refitted to
make a desired equation true. Its bounds are uniform in h and the
classical stage after the dimensional factor ell^(2-sigma) is removed.

For subcritical NON-EVEN residual rows the first Taylor moment is
present as well. It cannot be discarded:

    b_I,ell=int_(|w|<=ell) w b_I(w)nu(dw),
    J_ell=S_h^*[sum_I b_I,ell a_I],
    |J_ell|<=C ell^(1-sigma) v
             <=C' ell^(1-sigma)u.                   (C13)

The physical first moment vanishes. For even residual rows all these
first moments vanish too, but the observation/transport commutator
remains. The large-mark actions and the exact Taylor remainder are
also still parts of any forward equation.

## 6. Precise scope and remaining analytic obligation

C8 removes one concrete full-PHASE carrier mismatch after this stable
velocity observation: the physical part has a uniform fraction of the
actual whole observed occupation. C12 uses that comparison to place
the combined physical/residual small-mark matrix on the physical
observed carrier, while C10 preserves payment of the original fields.

The stable observation does not commute with kinetic transport.
Neither C8 nor C12 is a local adjoint equation, a posterior-current
identity, a bound on the remaining cross current, or a comparison of
different initial-color laws. Replacing the stable observer by a
Gaussian in C6 is not justified: the residual resolvent has polynomial
tails, and such a replacement would destroy the upper comparison.
Any local or entropy closure must retain the actual commutator, all
remaining jumps, and the native-field versus posterior distinction.
The unrestricted Holder target remains open.
