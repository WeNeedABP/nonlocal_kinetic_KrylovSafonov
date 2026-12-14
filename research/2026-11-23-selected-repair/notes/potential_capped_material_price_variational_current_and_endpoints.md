# A bounded material price preserves the power floor and native endpoints

Date: 23 November 2026 UTC. Author: `/root/repository_history`.
Identifier: **PCM37**.
Status: proved variational identities, native endpoint comparisons and
conditional current allocation for a NEW objective. Its complete rough-row
current estimate is open. The actual-law construction is a separate task;
no old optimizer is declared to optimize this objective.

## 1. Inputs and the new objective

The old power variables and receiving identity are RCD37,
`challenge_rough_row_covariance_and_true_receiver_decomposition.md`, exact
`445f86586419687d3687c5f6a24e4fb1b6f72060`, audited at
`fbac3e00ba3dc07146bae90978323880661bb3d1`. The positive constant-row
reserve is BRH37, `root_reverse_holder_uniform_relaxed_gaussian_reserve.md`,
`3f6f2d6eb3dfa164570f1538d93228dfdcc96fff`, independently audited at
`8b3b55c16a2cf36b6f9eef8397162c37833677eb` and
`b86170073b4fb72033fa2e21451333051ef418ba`.

Use VSL37's original native fields `v_i=u_i^alpha`, `alpha>=2`, and
source constraints, exact `2e9f66627ea66e4c359768e9340fdaa44491b746`,
audited at `a82520906316c53dc24b79808e63cf842ae925ea`. Its law will have
to be reconstructed for the new raw objective below. The native endpoint
inputs are UPF37, `5bd98ebc68f0fb89132bb2345ee0df2d3282945c`, and NPR37,
`f4f9911ab892b00430116eb2e4d469c0ef4f462a`, independently audited at
`05ec776382e8ff35afef634583b3c8425895919e`.

Fix one actual finite prior mu, a positive Gaussian K=K_Gamma, and
`0<p<=1/4`, `m=2/p`. Set `P=K*mu`. For one feature `0<=v<=1`, define

    N_p(s;mu)=int P^(1-p) [K*(s^m mu)]^p,
    F_k(v;mu)=inf_(0<=s<=v) [N_p(s;mu)+k int(v-s)dmu],    (P1)

where the price cap `k>=2` is fixed independently of p and the native
height H. The two-slot objective is the sum of P1, with the SAME base P
in both slots. The scalar s is a measurable function of the original
source, not a separate hidden-output or receiving-mark decision. A lifted
source may include an immutable cohort label; it is still the same prior.

The infimum is a convex optimization in s. In particular the conditional
`L^m` norm squared is convex, so N_p is convex and monotone in s. On a
nonzero slot the optimizer is unique mu-almost everywhere by strict
convexity. Existence and weak-prior continuity can be established by the
relaxed-measure argument in the separate law construction. The identities
below are first made on positive regularized bands, and then apply to a
minimizer by the usual monotone/weak limiting argument. No positive lower
bound on the native feature is needed for the inequalities stated here.

An exact joint variational form is

    F_k(v)=inf_(0<=s<=v, f>0)
      int mu(dz) K(y-z)[p s(z)^m f(y)^(2-m)+(1-p)f(y)^2]dy
                               +k int(v-s)dmu.          (P2)

The integrand in s,f is jointly convex. Minimization over f gives
`f=(K*(s^m mu)/P)^(1/m)`. Source minimization must remain outside the
Gaussian conditional expectation; minimizing s separately at each y
would be a different objective.

## 2. Exact source clipping and bounded Euler tests

At the optimizer write

    A=K*(s^m mu), R=A/P, f=R^(p/2),
    B=K*(R^(p-1)), J=K*(R^p), C=s^m B,
    eps=p/(2-p), pi=2s^(m-1)B.                         (P3)

For a nonzero slot B is finite and positive on fixed source compacts in
the positive-age Gaussian setting. Sourcewise stationarity gives the
canonical representative

    s=min(v,(k/(2B))^eps),
    0<=pi<=k,       (k-pi)(v-s)=0.                     (P4)

The effective derivative with respect to the original v is exactly pi,
including the saturated branch. On a zero slot all values are obtained
by the corresponding one-sided limiting formulation. In particular the
source price is bounded without a polynomial lower mass hypothesis.

The exact raw mu-Euler test is

    Psi=(1-p)J+pC+k(v-s).                              (P5)

It is bounded: `0<=Psi<=1+k v`. Indeed R<=1, and
`pC+k(v-s)<=k v`, by P4. If `v_0+v_1<=1`, the complete two-slot raw test
is at most `2+k`. These are global output-integrated bounds, including
outside the native feature support; they do not impose a receiving cutoff.

## 3. Complete physical receiving identity

Fix a source z and oriented physical shift h=Lw. Primes denote the TRUE
receiver z+h, including the canonical optimizer s at that receiver. Put
`d=v-s>=0`. The native-v physical completion is

    P_cap(z,h)=Psi(z+h)-Psi(z)-pi(z)[v(z+h)-v(z)].      (P6)

Direct subtraction, using exactly the old source pi, proves

    P_cap=P_power,s+(k-pi)[d(z+h)-d(z)],
    P_power,s=(1-p)(J_h-J)+p(C_h-C)-pi(s_h-s).          (P7)

The additional term is NONNEGATIVE at every source and mark. If d(z)>0,
its coefficient vanishes by complementarity. If d(z)=0, its receiving
increment is d(z+h)>=0. This simple inequality was also independently
derived by the root after the new objective was proposed.

Consequently the full exact RCD receiving split remains available:

    P_power,s=S_s+E_rec,s,
    S_s=(1-p)(J_h-J)+(2-p)C[1-(B/B_h)^eps],
    E_rec,s=p B_h D_m(s_h,s(B/B_h)^eps)>=0.             (P8)

There is no native u-to-v map Bregman in P8; that original chain birth
remains upstream in the declared VSL source constraint. The clipping
excess in P7 is a new nonnegative term and is not spent in P8.

For every physical row q>=a>0, the constant floor in P8 therefore has
the SAME BRH lower bound, with actual colored measure `s^m mu`:

    c a p^(sigma/2) kappa^(sigma-2) V_L
             -C a p^(1+sigma/2) kappa^sigma mu(1),     (P9)

where `V_L=p(1-p) int P R^p |L^T grad log R|^2` and
`kappa^2 I=L^T Gamma^(-1)L`. The rough posterior-row covariance of RCD
is still present. It must not be removed by inserting q into BRH's
analytic source reassignment. P7-P9 preserve the positive floor; they
do not constitute a complete lower current estimate for arbitrary q.

All identities can first be integrated on a finite symmetric mark
annulus. The minimized raw test has the regularity of a C^1 matched
envelope in its smooth arguments; the clipped s itself may have a
first-derivative corner. One does not separately differentiate an
uncompensated stable generator of s at that corner. The combined
receiving remainders in P7-P8 and the original paired raw test are the
objects used for the full-tail limit. No infinite gain/loss cancellation
is asserted term by term.

## 4. Material and covariance derivatives are still literal

For a sufficiently regular actual marginal and original native field,
the variational envelope gives

    F_k'=int L_q Psi dmu + int pi Yv dmu + Copy_cap
         =int q P_cap dmu dnu_sigma
                           +int pi A_q v dmu + Copy_cap. (P10)

The source gradient is bounded by k, so the actual VSL lower source
constraint supplies

    int pi A_qv >=-k mu(1) F(t)
                  +delta_v int pi J_v+rho_v int pi B_alpha. (P11)

For two slots sum the displayed quantities. The stronger absolute
source/material estimates obtained from the pooled native action
ledger can also be multiplied by k. This uses a new law satisfying
the SAME constraints, not the old optimizer without reconstruction.

For a differentiable deterministic covariance, the envelope theorem
holds with v and mu fixed: the s-variation of P1 cancels by its source
stationarity and the fixed constraint s<=v. Thus Copy_cap is exactly
the derivative of N_p(s) at the OLD optimized s. In particular for
the DGI covariance it is

    Copy_cap=-(p A_scale/2) tau^(2/sigma-1) V_L.         (P12)

There is no extra s-time derivative in P10-P12. This is an infinitesimal
deterministic-observer identity. For a finite covariance enlargement
Gamma to Gamma+Delta, source reoptimization need not be unchanged.
The honest finite comparison is instead

    0<=F_(Gamma+Delta)(v)-F_Gamma(v)
          <=N_(Gamma+Delta)(s_old)-N_Gamma(s_old),      (P13)

because Gaussian data processing increases N(s) for every fixed s,
and s_old is an admissible trial at the new covariance. No equality
with an old fixed-s finite-copy adaptation is claimed.

## 5. Fine baseline and coarse entrance survive

For every k>=2, Jensen and `0<=s<=v<=1` give

    int v^2 dmu <=F_k(v)<=N_p(v).                      (P14)

Indeed `N_p(s)>=int s^2`, while
`s^2+k(v-s)>=v^2` since `v+s<=2`. The upper bound uses s=v. Therefore
the new nonnegative gap above the ORIGINAL native baseline is squeezed:

    0<=F_k(v)-int v^2<=N_p(v)-int v^2.                 (P15)

For `v_i=u_i^alpha`, the baseline is still `sum int u_i^(2alpha)`.
The entire established UPF fine-face bound and its O(alpha/H) floor
therefore remain valid as upper bounds. The auxiliary clipping s is
not substituted for u in native cap geometry.

At the precise two-atom coarse entrance let masses w_i>0 sum to one,
and slot i have own value t_i in (0,1] only at its own atom. At s=v,

    N_i=t_i^2 int P^(1-p)(w_i K_i)^p,
    pi_i(own)=2 N_i/(w_i t_i)
                         <=2 w_i^(p-1)t_i<=2/w_i.      (P16)

Thus `k>=2/min_i w_i` makes s=v satisfy all source KKT conditions.
Convexity then gives equality `F_k(v)=N_p(v)` at this entrance.
For equal half masses k=4 suffices. In particular NPR's exact coarse
factorization and its fixed-native-stage-before-p order are preserved
without any new 1/p entrance-height accuracy requirement. P16 applies
to that literal entrance; it does not replace an arbitrary evolved
cohort by two atoms.

## 6. A genuine L1 transfer to passive entrance labels

The new objective is monotone and k-Lipschitz in its ORIGINAL source
feature:

    |F_k(v;mu)-F_k(w;mu)|<=k int|v-w|dmu.             (P17)

For v<=w the upper bound follows by testing w with the v-minimizer.
For the lower bound, take any t<=w and replace it by s=min(t,v).
Monotonicity of N_p and `w-t>=v-s` imply the desired inequality.
General v,w follow by their pointwise minimum and maximum. This proof
does not assume differentiability of the infimum.

On the actual common law lifted by its immutable entrance tag I_i,
the native own-feature ledger bounds `int|v_i-I_i|` by the corresponding
true entrance defect plus O(alpha/H) and approximation forcing. For
two disjoint native features the other-tag contribution is bounded
by the own deficit. P17 therefore transfers the clipped objective to
passive tags at the honest O(k alpha/H) scale, with the actual entrance
defects retained. The bad-mass exponent does not become p in this
comparison, unlike the original unbounded material-price power sum.

This observation alone is NOT a passive-tag current theorem. Even
for an immutable feature the optimized source s depends on phase;
the exact raw test P5 and all its receiving increments remain. A
current estimate for an unclipped passive affinity cannot simply be
imported after this new source minimization.

## 7. Concrete remaining question

The new objective has a bounded source gradient, a global bounded
raw test, the old coarse gap, the old fine upper bound, the exact
deterministic copy Fisher, and the BRH constant physical floor. Its
remaining covariance is still the RCD base-versus-colored row
reassignment, now with the clipped source feature s and bounded
original material price pi. One must prove a complete rough-row
estimate using this cap, the actual source law and its true receiving
surplus, or otherwise identify the remaining obstruction. None of
P1-P17 asserts that this last comparison has been proved.
