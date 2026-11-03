# Arbitrarily small residual jump activity can preserve a fixed singular terminal support

Date: 3 November 2026. Author: `/root/communication`.
Status: complete auxiliary proof candidate; independent audit requested.

This extends the inherited STC singular-terminal construction. It is a
diagnostic for a proposed density-propagation step, not a counterexample to
the authoritative backward Holder estimate. The new features are a fixed
physical small-jump cutoff, an arbitrarily small contrast perturbation,
an arbitrarily small residual quadratic-variation budget, and ONE fixed
Lebesgue-null terminal set while that cutoff tends to zero. In particular,
neither smooth full-phase initial data nor strong path closeness to an
additive process justifies passing a fixed Borel endpoint classifier.

All conclusions concern one deterministic terminal time. No failure of
uniform absolute continuity of TIME-POSITION OCCUPATION is asserted.

## SRS1. Statement

Fix `0<sigma<2`, `T>0`, and `0<eta<1/4`. Write

    nu(dw)=c_sigma |w|^(-1-sigma) dw,

normalized so its real-line generator on periodic functions is
`-L=-(-Delta)^(sigma/2)`. There exist a Lebesgue-null Borel set
`N subset R`, independent of `epsilon in (0,1]`, and for every such
epsilon a Borel scalar common state field `a_epsilon(t,x,v)` such that

    |a_epsilon-1|<=eta/2,
    K_epsilon(t,x,v,v+w)
      =[1+(a_epsilon(t,x,v)-1)1_(|w|<=epsilon)] nu(w).       (SRS1)

There is an actual conservative kinetic law with `X'=V`, zero symmetric
velocity drift and no continuous velocity martingale, having this row on
`[0,T]`, for which

    P(X_T in N)=1.                                         (SRS2)

The same field can be used with a smooth compactly supported full-phase
initial probability density. Indeed its projected terminal support is N
for every initial phase distribution: changing the initial distribution
does not change the field or N.

The row has the fixed structural bounds

    (1-eta/2)nu <= K_epsilon <= (1+eta/2)nu.

Its jumps of size greater than epsilon are EXACTLY the same additive
stable row, independent of state and time. Let

    nu_epsilon^0(dw)
       =[1-eta 1_(|w|<=epsilon)]nu(dw).                     (SRS3)

On a common probability space one can realize the actual law and the
additive kinetic law `(Xbar,Vbar)` with this deterministic row and the
same initial phase so that

    E sup_(t<=T)|V_t-Vbar_t|^2
       <=C_sigma eta T epsilon^(2-sigma),
    E sup_(t<=T)|X_t-Xbar_t|^2
       <=C_sigma eta T^3 epsilon^(2-sigma).                (SRS4)

No individual second velocity moment is needed: the large jumps are
shared and cancel in these differences. The additive terminal position
has a Lebesgue density. Consequently, in the convention
`||mu-nu||_TV=sup_A|mu(A)-nu(A)|`,

    ||Law(X_T)-Law(Xbar_T)||_TV=1                           (SRS5)

for every epsilon, and the SAME fixed test `1_N` witnesses this equality.

## SRS2. The circle symbols, including the moving truncation

On the circle `R/(2pi Z)`, normalized measure is `dy/(2pi)`. For r>0
define the positive truncated operator L_r by

    L_r exp(imy)=psi_r(m) exp(imy),
    psi_r(m)=c_sigma int_(|z|<=r)(1-cos(mz))|z|^(-1-sigma) dz.

Thus `psi_infinity(m)=|m|^sigma`. For nonzero m,

    0<=|m|^sigma-psi_r(m)<=C_sigma r^(-sigma).              (SRS6)

If `|m|r` exceeds one fixed structural constant, then

    psi_r(m)>=|m|^sigma/2,
    |psi_r(m)^(-1)-|m|^(-sigma)|
        <=C_sigma r^(-sigma)|m|^(-2sigma).                 (SRS7)

These follow directly by bounding the deleted tail by
`2c_sigma int_(|z|>r)|z|^(-1-sigma) dz`. L_r is inverted only on
mean-zero trigonometric polynomials; its zero mode is never inverted.

Let f>0 be a real trigonometric polynomial, D its degree,
`S_f=sum_m |fhat(m)|`, and k>2D. Set `g=f cos(ky)`; its mean is zero.
All its frequencies obey `k-D<=|m|<=k+D`, and their absolute Fourier
sum is at most S_f. For `kr` sufficiently large, (SRS7) and the
mean-value theorem for `z^(-sigma)` give

    ||L_r^(-1)g-k^(-sigma)g||_infinity
       <=C_sigma k^(-sigma)[D/k+(kr)^(-sigma)]S_f,
    ||L_r^(-1)Lg-g||_infinity
       <=C_sigma (kr)^(-sigma)S_f.                        (SRS8)

The estimates hold uniformly for a time-dependent r provided its
positive minimum over this ONE stage is inserted on the right.

## SRS3. An exact stage, with physical cutoff retained

Put `kappa=1+sigma`, `U=T^kappa/kappa`, and

    g_time(u)=[kappa(U-u)]^(1/kappa),
    r_epsilon(u)=epsilon g_time(u),       0<=u<U.           (SRS9)

The meaning of this moving cutoff will be checked in SRS7. For now
fix a stage `[u_n,u_(n+1)]` of length `Delta_n=c k_n^(-sigma)`.
Let H be smooth nondecreasing on [0,1], equal to 0 and 1 at the
endpoints, and with bounded derivative M_H. Fix

    theta=eta/8,              c>=16 M_H.

Assume the previous density f>0 has mean one, and the frequency k=k_n
satisfies the following bounds throughout this stage:

    Delta_n ||Lf||_infinity <= delta_n min f,
    ||L_r^(-1)(f cos ky)-k^(-sigma)f cos ky||_infinity
                                              <= k^(-sigma) f(y),
    ||L_r^(-1)L(f cos ky)-f cos ky||_infinity <= f(y)/16.    (SRS10)

SRS4 proves that all of them can be arranged with one fixed frequency
sequence and a sufficiently late starting index for every epsilon.
The second line uses a pointwise right side: the uniform error bound
is chosen below `k^(-sigma)min f`.

Write z=u-u_n, `h=H(z/Delta_n)`, and `P_z=exp(-zL)`. Define

    rho(u,y)=P_z f(y)+theta h f(y)cos(ky),
    b(u,y)rho(u,y)
      =-theta h L_(r_epsilon(u))^(-1)L(f cos ky)(y)
       -theta Delta_n^(-1)H'(z/Delta_n)
                              L_(r_epsilon(u))^(-1)(f cos ky)(y),
    a(u,y)=1+b(u,y).                                      (SRS11)

Since P is a positive contraction and
`||P_z f-f||_infinity<=z||Lf||_infinity`,

    (1-delta_n-theta)f <=rho<=(1+delta_n+theta)f.             (SRS12)

The coefficient numerator is

    a rho=P_z f
       +theta h[f cos ky-L_r^(-1)L(f cos ky)]
       -theta Delta_n^(-1)H' L_r^(-1)(f cos ky).            (SRS13)

By SRS10, the last two terms are bounded in absolute value by
`theta(1/16+1/8)f`. Thus, with `delta_n<=1/64` and
`theta<=1/32`, both rho and a rho are positive and

    |a-1|
      <=theta(1+1/16+1/8)/(1-delta_n-theta)
      <=2theta<=eta/2.                                   (SRS14)

The looser final bound is retained for later splitting. Direct
differentiation gives the exact forward equation

    partial_u rho=-L rho-L_(r_epsilon(u))((a-1)rho),        (SRS15)

because `partial_u rho+Lrho`
equals `theta Delta_n^(-1)H' f cos ky+theta h L(f cos ky)`.
This is the adjoint of the even operational row

    [1+(a(u,y)-1)1_(|z|<=r_epsilon(u))] nu(dz).

No approximation of that row or of its moving cutoff is made. The
next positive polynomial density is

    f_new=P_(Delta_n)f+theta f cos(ky),
    |f_new-f(1+theta cos ky)|<=delta_n f.                  (SRS16)

## SRS4. One frequency sequence works for all cutoffs

Choose once

    A=1+1/(2sigma),      k_(n+1)=ceil(k_n^A),
    Delta_n=c k_n^(-sigma),
    delta_n=2^(-n-10).                                    (SRS17)

The first integer k_1 will be taken sufficiently large. In particular
we arrange `k_n>4 sum_(j<n)k_j+4`,
`sum_n Delta_n<U/2`, and a geometric ratio between successive Delta_n.
All follow from (SRS17) once k_1 is large, since A>1.

Place the stages at

    u_n=U-sum_(j>=n) Delta_j.

Consequently their endpoints increase to U. On the n-th stage,

    min r_epsilon(u)
       >=epsilon(kappa c)^(1/kappa)k_(n+1)^(-sigma/kappa),
    k_n min r_epsilon(u)
       >=C_(sigma,c) epsilon k_n^(1/(2kappa)).             (SRS18)

For the second line use `k_(n+1)<=2k_n^A` and
`1-A sigma/kappa=1/(2kappa)>0`. This is why arbitrary
uncontrolled superlacunarity is NOT used: it could make the physical
small-jump cutoff too small by the end of a stage.

Begin the construction at any sufficiently late index N, with
f_(N-1)=1, and keep a=1 on [0,u_N). Iterating SRS16, as long as its
stage conditions hold, gives

    degree(f_(n-1))<=sum_(j=N)^(n-1)k_j<=2k_(n-1),
    S_(f_(n-1))<=(1+theta)^(n-N),
    min f_(n-1)>=(1-theta-1/64)^(n-N).                     (SRS19)

Thus their ratio is at most C_0^n for one fixed C_0. Also
`||Lf_(n-1)||_infinity<=degree(f_(n-1))^sigma S_(f_(n-1))`.
The three small quantities required by SRS10 are therefore bounded by

    C C_0^n (k_(n-1)/k_n)^sigma,
    C C_0^n [k_(n-1)/k_n+epsilon^(-sigma)
                                   k_n^(-sigma/(2kappa))],
    C C_0^n epsilon^(-sigma)k_n^(-sigma/(2kappa)).           (SRS20)

The first must be at most delta_n, and the other two below their fixed
thresholds. Since `log k_n>=A^(n-1)log k_1`, all three expressions
decay faster than any geometric sequence in n for every fixed epsilon.
Hence a sufficiently late N=N(epsilon) makes the conditions hold at
EVERY n>=N. This supplies an ordinary induction: SRS19 bounds all
possible previously constructed polynomials before the next stage is
chosen, so no circular condition on their coefficients occurs.

The sequence k_n, theta, and the null set defined next are independent
of epsilon. Only its finite starting index N(epsilon) changes.

## SRS5. One fixed null support for every late-started cascade

For n>=N define the tail Riesz product

    Q_(N,n)(y)=product_(j=N)^n [1+theta cos(k_j y)].

The dissociation in SRS4 gives mean one and weak convergence to a
probability mu_N. The same elementary Fourier calculation as STC4
shows, for j,l>=N and j!=l,

    int cos(k_j y)dmu_N=theta/2,
    int cos(k_j y)cos(k_l y)dmu_N=theta^2/4,
    int cos(k_j y)^2 dmu_N=1/2.                            (SRS21)

For `A_m(y)=2^(-m) sum_(j=1)^(2^m)cos(k_j y)`, orthogonality gives
`A_m->0` Lebesgue almost everywhere by Chebyshev and Borel--Cantelli.
Under every mu_N, omitting the finitely many j<N changes A_m by at
most `(N-1)2^(-m)`, and (SRS21) gives summable variance. Hence

    A_m(y)->theta/2                 mu_N almost everywhere.

Define the ONE Borel circle set

    N_circle={y: lim_(m->infinity) A_m(y)=theta/2}.          (SRS22)

It is Lebesgue null and has full mu_N measure for every finite N.
Let N be its countable real-line lift.

SRS16 and positivity of `1+theta cos(k_j y)` imply

    c_* Q_(N,n)<=f_n<=C_* Q_(N,n),                         (SRS23)

where c_*,C_* are positive finite constants from the products of
`1 +/- delta_j/(1-theta)`. They can be taken uniformly in N because
sum delta_j is finite. Every weak terminal limit of the f_n measures
therefore lies between c_*mu_N and C_*mu_N, and is supported on the
fixed N_circle. The existence and identification of the actual terminal
law are proved next.

## SRS6. Actual finite-stage and accumulating process

Here are explicit construction details needed because the cutoff moves
to zero in operational time. Work directly in PHYSICAL velocity, where
the cutoff is the fixed epsilon. For a>0 define the odd mark map, for
`0<|z|<=epsilon`,

    T_a(z)=sgn(z)[a^(-1)|z|^(-sigma)
                     +(1-a^(-1))epsilon^(-sigma)]^(-1/sigma). (SRS24)

It maps (0,epsilon) increasingly onto itself. Matching positive tail
integrals gives exactly

    (T_a)_# [nu restricted to |z|<=epsilon]
                   =a nu restricted to |w|<=epsilon.        (SRS25)

Equivalently,
`|z|^(-sigma)-epsilon^(-sigma)`
equals `a[|T_a(z)|^(-sigma)-epsilon^(-sigma)]`.
For a in a compact positive interval,

    |T_a(z)|<=C|z|,
    |T_a(z)-T_b(z)|<=C|a-b||z|.                           (SRS26)

The second inequality follows by differentiating (SRS24); its factor
`1-(|z|/epsilon)^sigma` is between zero and one. On each closed stage
the field a is smooth periodic in its scalar argument with a finite
Lipschitz constant. Thus the compensated small-jump integral using
T_a is Lipschitz in the phase variable in L2(nu), by
`int_(|z|<=epsilon) z^2 nu(dz)<infinity`. Picard iteration constructs
the stage solution. The large marks |z|>epsilon are unchanged and
have finite rate, so they are interlaced. Transport is the usual
integral of velocity. This gives actual finite-stage pathwise solutions.

The coefficient estimates in SRS14 are uniform across all stages, and
(SRS26) bounds every small physical integrand by C|z|. Across the
accumulation time T its compensated small-jump integral therefore has
finite L2 bracket and a cadlag extension. There are only finitely many
physical marks greater than epsilon on [0,T]. The velocity and its
transport integral extend through T, with no jump at that fixed time.
Choosing any admissible value of a at T changes no compensator. The
common field is Borel even though its spatial derivatives need not be
uniform across stages.

For completeness, the explicit circle marginal rho in SRS15 is the
actual finite-stage marginal. One may use backward duality exactly as
in STC5. On a fixed closed stage the operator is

    a L_r+(L-L_r)=aL+(1-a)(L-L_r).

Here r has a positive minimum, so L-L_r is a finite-measure operator
bounded on every spatial Sobolev space, with finite stage-dependent
bounds. The principal smooth positive coefficient aL has the weighted
coercive energy described in STC5; derivatives of a are finite on this
one stage, and the tail term is a bounded perturbation. Smooth backward
solutions and measure-solution uniqueness follow by that same energy
construction and duality. This justifies (SRS15) as a marginal identity,
not only as a formal forward equation. No uniform high-Sobolev bound
is needed at the stage accumulation.

## SRS7. Exact kinetic focal lift

Set, in physical time,

    G(t)=T-t,
    u(t)=int_0^t G(r)^sigma dr,
    Y_t=X_t+G(t)V_t.

Then `dY_t=G(t)dV_t`. At t<T, the operational jump z=G(t)w and
the clock `du=G(t)^sigma dt` change the physical row SRS1 into

    [1+(a(u,Y_(t-))-1)1_(|z|<=epsilon G(t))] nu(dz) du,

which is exactly the row in SRS15 because `G(t)=g_time(u(t))`.
Symmetric mark scaling introduces no drift: every changed truncation
annulus is symmetric. Therefore define

    a_epsilon(t,x,v)=a(u(t),x+(T-t)v).                     (SRS27)

It is a single Borel state field, independent of an initial label.
The preceding actual construction has this field and all the stated
structural bounds. Since V has a finite cadlag limit at T,

    X_T=lim_(t->T)Y_t.

If `Y_0 mod 2pi` is uniform, SRS15 identifies all finite-stage circle
densities with f_n, and SRS23 proves support on N_circle at T. An
explicit smooth compact full-phase initial law with this property is
obtained by taking independent V_0 with any smooth compact density and
X_0 with density

    [(2pi)^(-1)1_[0,2pi]] * chi,

where chi is any nonnegative smooth compact probability density. The
periodization of this X density is constant; thus `X_0+TV_0 mod 2pi`
is uniform even conditionally on V_0.

In fact the support conclusion holds for every initial phase law.
Before u_N the operational row is exactly the additive stable row,
and `u_N>=U/2`. Its circle kernel has upper and positive lower bounds
relative to uniform measure, depending on U and sigma only. For the
lower bound, split off one finite uniform circle-jump channel from the
periodized stable density; one such jump gives a uniform endpoint.
The upper bound is the absolutely convergent Fourier series of the
circle stable kernel. Every incoming circle law is therefore comparable
to uniform at u_N. Apply the SAME positive future Markov kernel of the
finite-stage construction and its cadlag terminal limit. It preserves
the comparison with the just-constructed singular reference law.
This is the CST argument with the moving small-jump cutoff retained.

Consequently many incoming distributions share this singular support.
It supplies no mutually singular input-label fibers under a common law.

## SRS8. Strong coupling and the fixed Borel trace obstruction

From SRS14 split the physical row as SRS3 plus

    b_res(t,x,v)1_(|w|<=epsilon)nu(dw),
    b_res=a_epsilon-(1-eta),
    eta/2<=b_res<=3eta/2.                                  (SRS28)

Use an independent additive driver with row nu_epsilon^0 and an
independent residual compensated small-jump driver; SRS24--26 with
`a=b_res` construct the latter on every finite stage. The residual is
odd and has zero symmetric-truncation drift. Its square bracket is

    E[M]_T
      =E int_0^T int_(|w|<=epsilon)w^2 b_res nu(dw)dt
      <=C_sigma eta T epsilon^(2-sigma).                  (SRS29)

The complete actual law is the same finite-stage law already identified
above; uniqueness on each stage and the cadlag extension preserve that
identification. Share the additive driver and initial state with
`Vbar=V_0+L^0`, `Xbar=X_0+int_0^. Vbar_r dr`. Then

    V-Vbar=M,             X-Xbar=int_0^. M_r dr.

Doob's L2 inequality and Cauchy--Schwarz give SRS4. The additive
terminal law has a density: its outgoing characteristic exponent is
bounded below by

    (1-eta)|xi|^sigma int_0^T(T-r)^sigma dr,

so its characteristic function is integrable. Convolution with any
initial projected law retains absolute continuity. The actual terminal
position is supported on the fixed null N, giving SRS5.

Thus arbitrarily small residual quadratic activity after an arbitrarily
smooth full-phase prior does NOT give a fixed-terminal uniform density
or uniform absolute continuity. This remains false when the Borel test
is fixed along epsilon, not merely when it changes with the small
parameter. The construction does not settle the corresponding
time-position occupation question, for which the terminal singleton
has zero physical-time measure. Any useful occupation proof must use
that additional chronological averaging in an essential way.

## Dependencies and exact remaining research obligation

Inherited sources read in full:

* `research/2026-11-01-window/lower_activity_stable_singular_terminal_construction.md`,
  STC1--7, blob `2f8cbf2760559d6748103b552b29e356fe60413d`.
* `research/2026-11-01-window/stable_diagnostic_common_singular_terminal_kernel.md`,
  CST1--4, blob `c728c80f9703dc81d8cc67c0ff11a2c7fb067103`.

The stage formula SRS11, bounded-superlacunary scheduling SRS17--20,
small physical residual SRS28--29, and fixed null support across
epsilon are the new refinements. The finite-stage energy construction
is inherited from STC with an explicitly bounded tail perturbation.

For the original target, a replacement/fast-reset route still needs a
genuine bound on TIME-POSITION OCCUPATIONS or a source-retaining Borel
trace, with its actual common profile and true postsource futures. This
note rules out substituting fixed-terminal density propagation for that
bound. It neither proves nor refutes the target Holder estimate.
