# Independent audit of the fractional rank-crossing supermartingale

Date: 2026-10-25. Reviewer: `/root/rank_spread/audit_fractional_rank`.
Verdict: **NO_GAP_FOUND** for the stated fixed-population auxiliary theorem.
This is an independent LLM mathematical review, not formal verification or
external expert certification. The original unrestricted Holder target
remains unresolved.

## A1. Material reviewed and provenance

I read the whole candidate `fractional_rank_supermartingale_20261025b.md`,
the whole dependency `many_copy_fractional_spread_20261025.md` (MFS), the
whole `many_copy_log_spread_20261025.md` (MLS), and the whole `checkpoint.md`,
including its exact original target. I reconstructed the estimates below
instead of accepting MFS's prior review status as a premise. I also inspected
the NMR references in the local index; NMR is not needed for this proof.

Reviewed content is identified by Git blob hashes:

| File | Git blob |
| --- | --- |
| `fractional_rank_supermartingale_20261025b.md` | `4ea84e2b4571091243a96f57be09ade400ccac24` |
| `many_copy_fractional_spread_20261025.md` | `012c982ceab9878995f915d9ef3514abf93cad03` |
| `many_copy_log_spread_20261025.md` | `e21364f3860150f5f21ff299721a191df52353ce` |
| `checkpoint.md` | `eaa4fc4318f9e47f80e3ff1f890e741aa5a73e0a` |

Review discussion was limited to scope and wording: I reported that the
beta=1 obstruction must be distinguished from failure of a dimension-uniform
radial majorant, and that the optional sign-limit interpretation needs an
approximate identity. The author clarified FRS3 and FRS5 before the final
candidate hash above was recorded. I did not change the candidate. The review was not blind;
the source and the author's proposed argument were available throughout.
The local MLS geometry was checked directly; the older MLS blob mentioned
inside MFS was not independently fetched or assumed identical to this copy.

## A2. Reconstruction of the inverse-spread dependency

Let `P` be the orthogonal projection removing the block average,
`a_N=sqrt(1-1/N)`, `r=(epsilon^2+|U|^2)^(1/2)`, and
`q_i=P e_i w`. Then `|q_i|=a_N|w|` and

    |U+/-q_i|^2+epsilon^2
      =r^2[1+t^2+/-2c_i(omega)t],
    t=a_N|w|/r,
    c_i(omega)=U_i dot omega/(a_N r).

The centered increment of `-r^(-beta)` is therefore exactly MFS1.2.
The coefficient satisfies `|c_i|<=1`, and

    sum_i (|U_i|/(a_N r))^2 <= N/(N-1) <=2.

For `q=beta/2`, at `c=0` the centered increment factor is at least
`a_beta min(t^2,1)`, with the stated positive `a_beta`. Differentiating
the sum of the two inverse powers twice in `c` gives the stated bound
`B_beta t^2(1+t^2)^(-q-2)` on `|c|<=1/2`. Taylor's theorem introduces
the factor one half. Thus the choice
`c_0^2=min(1/4,a_beta/B_beta)` really gives
`D_beta >= (a_beta/2)min(t^2,1)` in every good direction.

At most `M_beta=ceil(2/c_0^2)` blocks are bad. Every good block is
nonnegative at all radii, and integration of its annulus `1<=t<=2`, with
the one-half centered-generator factor, gives exactly

    lambda g a_N^sigma r^(-beta-sigma),
    g=|S^(d-1)| a_beta (1-2^(-sigma))/(4 sigma).

For every bad block the negative part is uniformly `O(t^2)` at zero,
bounded by `2|1-t|^(-beta)` on `[1/2,3]`, and absent for `t>=3`.
The corresponding stable integral is finite using `sigma<2` and
`beta<1`. Its bound is `Lambda b a_N^sigma r^(-beta-sigma)`.
The displayed MFS choice of N makes

    lambda g(N-M_beta)-Lambda b M_beta >= lambda g N/2.

Consequently MFS1.1 holds, for example with
`c_M=2^(-1-sigma/2)g`. The signs and both ellipticity constants are used
correctly. Arbitrary dependence of each kernel on the complete predictable
history does not change this pointwise calculation.

For fixed epsilon, `Y_epsilon=r^(-beta)` is a bounded smooth velocity
test with a bounded jump generator. Dynkin and Jensen give

    y'(t)<=-k E[Y_epsilon^(1+sigma/beta)]
          <=-k y(t)^(1+sigma/beta),
    k=c_M lambda N.

Since `y(0)<=epsilon^(-beta)`, integration yields

    y(t)<= [y(0)^(-sigma/beta)+k(sigma/beta)t]^(-beta/sigma)
         <= [k(sigma/beta)t]^(-beta/sigma).

The inequality is valid for every positive deterministic time and every
initial law. No conditioning, independence, or initial velocity moment
has entered. Monotone convergence proves MFS4.2. The full stable bounds
at all jump sizes are material to this global estimate; the candidate
does not replace them by a retained-jump version.

## A3. Reconstruction of the absolute angular jump bound

Fix a linear functional ell on the centered subspace with norm at most L,
and put `h(U)=ell(U)r^(-p)`, `p=beta+1`. For unit vectors a,b its Hessian is

    D^2 h[a,b]
      =-p r^(-p-2)[ell(a)(U dot b)+ell(b)(U dot a)
                                  +ell(U)(a dot b)]
       +p(p+2)ell(U)r^(-p-4)(U dot a)(U dot b).

It follows that `|D^2h|<=C_beta L r^(-beta-2)`, with a constant independent
of the centered ambient dimension. Also `|h|<=L r^(-beta)`, and r is
one-Lipschitz.

For `|q_i|<=r/4`, every point on each segment has radius at least `3r/4`.
The absolute centered difference is therefore at most
`C_beta L r^(-beta-2)|q_i|^2`. Its stable integral is finite because
`sigma<2` and is bounded by `C Lambda L a_N^sigma r^(-beta-sigma)`.

On `r/4<=|q_i|<=4r`, put `t=|q_i|/r` and `b=|U|/r`. The reverse triangle
inequality gives both new radii at least `r|t-b|`. Thus the absolute
centered difference is bounded by

    2 L r^(-beta)(|t-b|^(-beta)+1).

The radial stable weight is bounded on `[1/4,4]`, and the integral of
`|t-b|^(-beta)` over this interval is uniformly finite for `b in [0,1]`
exactly in the stated range `beta<1`. This remains a valid majorant when
the actual denominator is regularized by epsilon; infinity at a single
radial point is harmless. No lower bound on the spread of the other
blocks is used.

For `|q_i|>=4r`, both new radii are at least `3|q_i|/4`, and the absolute
centered difference is bounded by `C L r^(-beta)`. The stable tail pays
the same power. Angular integration supplies only the finite sphere area.
Evenness permits the centered representation with factor one half, and
`a_N^sigma<=1`. This proves FRS2.1 with precisely its claimed structural
dependence and without regularity of the kernel in w or the state.

## A4. Signed storage, constants, and exact transport

For fixed positions the coefficients of the pairwise linear form have
Euclidean norm at most `(N-1)sqrt(N)=L_N`, since each particle coefficient
is a sum of N-1 vectors of length at most one. Hence

    |H_epsilon|<=L_N Y_epsilon,
    |sum_i L_i H_epsilon|<=C Lambda N L_N r^(-beta-sigma).

Positions do not jump, so freezing these coefficients during each
velocity jump is legitimate even for fully coupled predictable kernels.
For

    A>=2L_N,
    A c_M lambda>=2 C Lambda L_N,

the storage `F_epsilon=A Y_epsilon+H_epsilon` is nonnegative and bounded
above by `(A+L_N)Y_epsilon`, while

    sum_i L_i F_epsilon
      <=-(A c_M lambda N/2)r^(-beta-sigma).

All N factors cancel in the required choice of A as stated; its remaining
dependence is structural. During kinetic transport U and r are fixed.
Writing `D_ij=(X_i-X_j) dot e` and `A_ij=(V_i-V_j) dot e`, one has
`T D_ij=A_ij` and `S_delta'=2 eta_delta`. Thus

    T F_epsilon
      =-2 sum_(i<j) eta_delta(D_ij) A_ij^2/r^(beta+1).

There is no mean-velocity remainder, coefficient derivative, or lost
membership term for this fixed population. This establishes the full
pointwise dissipation inequality underlying FRS4.1.

## A5. Stopping, localization, and limits

At fixed epsilon, F is bounded by `(A+L_N)epsilon^(-beta)` globally.
Its velocity generator is bounded, and its transport derivative is
locally bounded at each fixed delta. Smooth eta need not be globally
bounded: its boundedness on every compact interval suffices here.

The localized bounded-test Dynkin formula used in the candidate is
justified from the assumed usual smooth-test martingale formulas. One
can first cut F off smoothly outside increasingly large state balls.
On a fixed smaller compact set, the transport and small-jump expressions
eventually agree. The remaining jump-generator error tends uniformly to
zero: F and its cutoffs have a common fixed-epsilon bound, and the upper
stable tail beyond a growing radius tends to zero. This extension uses
no first velocity moment. Applying the resulting stopped formula on
`[t_*,tau wedge rho_m]`, where rho_m is the compact exit time after t_*,
gives FRS4.1 at the localized level.

The terminal storage is nonnegative and can already be dropped at this
stage. A nonexplosive cadlag finite-dimensional path is bounded on each
finite time interval, so `tau wedge rho_m` increases to tau almost surely.
Fatou (or monotone convergence along the increasing stops) passes the two
nonnegative integrals to the limit. If one retains the terminal storage,
bounded convergence is available at fixed epsilon. No estimate at the
random terminal time is required.

The deterministic starting endpoint is at most

    E F_epsilon(t_*) <= (A+L_N)[k(sigma/beta)t_*]^(-beta/sigma).

In particular the candidate does not apply the deterministic-time ODE
bound at an arbitrary starting stopping time. Sending epsilon down to
zero uses monotone convergence on each nonnegative integrand. At R=0,
every pair numerator A_ij is zero and the regularized trace is identically
zero, so the specified zero convention agrees with its limit. The inverse
spread conclusion, or equivalently deterministic-time MFS followed by
Tonelli, implies that this exceptional set has zero `dt x P` measure at
positive times. The constants are independent of delta, tau, T, and the
initial law, as asserted.

## A6. Scope and nonissues

No velocity moment or independence hypothesis was found hidden in the
argument. The required assumptions are genuinely the stated ones:
fixed labels, an existing nonexplosive process, single-block jumps,
even predictable kernels with full global stable bounds, zero additional
velocity drift, no continuous velocity martingale part, and the assumed
smooth-test martingale/Dynkin formulas. Simultaneous coupled jumps, killed
or spatially reselected populations, and arbitrary stopping-time starts
are not supplied by this theorem.

The beta=1 discussion in the reviewed FRS5 correctly distinguishes the
dimension-uniform radial proof from possible angular improvements in
higher dimensions. The sign-limit interpretation in FRS3 now explicitly
requires an approximate-identity choice of eta_delta; an arbitrary family of
smooth even probability densities need not have that limit. This is not
used in FRS1.1, which is a uniform mollified estimate, and does not affect
the verdict.

The original target asks for a uniform Euclidean interior Holder bound
for arbitrary measurable increment-even kinetic kernels. The reviewed
estimate neither dominates unweighted projected collision density nor
controls the membership flux created by replacing the fixed population
with nearby spatial ranks. It is therefore an auxiliary advance only.
No complete proof, counterexample, or full-target audit is certified here.
