# Raw focal shells: the reciprocal comparison is singular on actual path space

Date: 2026-10-29. Author: `/root/receiver_trace`.
Status: complete actual-law diagnostic; author checked, independent
audit requested. This is NOT a singular-occupation or classical-PDE
counterexample.

Exact inputs:

* RMT, `trace_raw_mark_reciprocal_entropy_threshold.md`,
  `1b87ba6ae74a1c561ddf2237eab22ac663c9e264`;
* SEC, `trace_smooth_shell_endpoint_cone_carrier.md`,
  `368f441dc47a034c7d94047e6997b9e4fa907087`, whose finite-annulus
  backward-test argument also applies to the indicator profile;
* RCG, `coupling_reciprocal_clock_generator.md`,
  `eb05e2790378d92ae58269a5194d84d2825a52e3`;
* ASH, `trace_all_orders_singular_line_hitting.md`,
  `4c695d135f9940f65d825d140fac0874a66daa90`;
* BCS, `trace_bounded_copy_spectrum_uniform_occupation.md`,
  `9787c61555d466c8384379df896b0bb8ee569412`.

All statements keep a fixed order `1<=sigma<2`, fixed positive
`a0>epsilon`, and a fixed sufficiently large geometric ratio.

## RAD1. The two actual laws and the precise conclusion

Let `p=1+sigma`, choose a sufficiently large odd integer B, and put

    n_j=N0 B^j,       M_j=n_j^(1/p),       tau_j=M_j^(-sigma),
    m_j(s)=n_j[tau_j-((s-H) mod tau_j)],
    theta_j(s,y,r)=cos(n_j y+m_j(s)r).

The particular common focal level H may be any fixed real number.
Let the raw target be

    a(s,y,r,z)=a0+epsilon sum_j theta_j(s,y,r)
                                  1_(1<M_j|z|<2).       (RAD1.1)

The actual target kinetic law P exists and is well posed by the
same CFU construction, and satisfies BCS when B also meets that
source's condition. No mark smoothing is used here.

Fix a compact positive reciprocal cone K and start at a deterministic
clock time s0 with reciprocal velocity strictly inside K. Fixed
initial position and velocity suffice; bounded mixtures also suffice.
Let Q be ANY actual reciprocal law obtained from the raw ASH original
even linearized-principal row up to first cone exit, then appended
with the target a. In particular, before exit its EXACT row is

    q(s,y,r,z)=|1+z/r|^(sigma-1)
                           a(s,y,r,rz/(r+z)),           (RAD1.2)

with the exact principal-value drift, and afterward its row is a.
The canonical velocity R is cadlag, the canonical position Y is
continuous with Y'=R, and kappa denotes first exit of R from K.
The actual exit jump is included in the q regime. Existence of the
raw original state law for these countable-reset clocks follows by
ASH3's finite-head argument and RMT4's generator-continuity check.

For EVERY fixed clock horizon S>s0, the following hold.

1. Under P and under Q, for each fixed s in (s0,S], infinitely many
   `theta_j(s,Y_s,R_s)^2` are bounded below by a fixed positive
   constant, almost surely. The same assertion holds for almost
   every s simultaneously, almost surely.
2. Under Q, both reciprocal relative-entropy rates and the Hellinger
   rate are infinite at almost every time before kappa. Their time
   integrals on `[s0,S]`, with the pre-exit indicator, are infinite
   almost surely. The same coefficient functionals diverge under
   the target P before its own first exit from K.
3. The target law P and the reciprocal law Q are mutually singular
   on the finite-horizon path space. A separating event can be
   chosen to depend only on the stopped prefix through kappa.

The proof below uses actual source dynamics and explicit finite-mark
likelihoods. It does not infer any of these assertions from Lebesgue-
almost-everywhere coefficient-state divergence alone.

## RAD2. A uniform conditional square-phase bound on one microscopic cycle

Fix a terminal clock s and a shell j with `s-tau_j>=s0`. Rescale the
last interval of length tau_j by

    u=(clock-(s-tau_j))/tau_j,     xi=n_j Y,     eta=M_j R.

Its own raw shell has multiplier

    a0+epsilon cos(xi+c(u)eta) 1_(1<|z|<2),

where the deterministic sawtooth c(u) takes values in [0,1] and has
at most one interior reset on this unit interval. The terminal
square phase is `cos(xi+c_* eta)^2`, with `c_* in [0,1]` the prescribed
right-continuous terminal clock value.

Consider this ONE-band process. Use the additive reference multiplier
`a0-epsilon 1_(1<|z|<2)` and dominating finite Poisson proposals of
rate

    R_*=2epsilon int_(1<|z|<2) |z|^(-1-sigma)dz.

The accepted proposal rate is epsilon times `(1+cos)` on that annulus.
On the independent event of no dominating proposal, the process is
exactly the additive reference. This reference contains an independent
`(a0-epsilon)`-stable component. The modulus of the characteristic
function of its terminal linear phase, at frequency two, is at most

    exp[-(a0-epsilon)c_sigma 2^sigma
                               int_0^1(c_*+u)^sigma du]
       <=exp[-(a0-epsilon)c_sigma 2^sigma/(1+sigma)]<1.

The other additive component can only decrease that modulus.
For every initial phase pair, the reference expectation of cos^2
is therefore at least a fixed b0>0. Positivity of cos^2 and the
no-proposal event imply the uniform ONE-band bound

    E_one[cos(xi_1+c_* eta_1)^2]>=b_*:=exp(-R_*)b0>0.    (RAD2.1)

Let U be its backward terminal-square test. On the unit interval,

    |U|<=1,       ||D^2_(xi,eta) U||infinity
                   +||D_(xi,eta) U||infinity<=C.         (RAD2.2)

Indeed the additive kinetic semigroup preserves bounded derivatives
up to a fixed affine factor on this time interval. The finite-annulus
perturbation is bounded on C_b^2, with coefficient derivatives
uniformly bounded because `0<=c(u)<=1`. Its differentiated bounded-
perturbation series gives RAD2.2. The reset is patched at its single
time. No derivative of the raw MARK indicator is involved: derivatives
act on the test and on the phase coefficient, not on the mark set.
All constants are uniform in j, s and c_*.

In the full target, coarser shells lie at rescaled marks of size at
least Q, and finer shells at size at most 2/Q. The bounded-test and
centered second-difference bounds in SEC give a unit-time error at
most

    C epsilon[Q^(-sigma)+Q^(-(2-sigma))].

Choose Q, hence B, large enough that this is at most b_*/4. This is
one fixed choice for the whole infinite law. Thus under the full
target, conditional on its complete actual past,

    E_P[theta_j(s,Y_s,R_s)^2 | F_(s-tau_j)]>=3b_*/4.     (RAD2.3)

For the pasted reciprocal Q, RCG4 contributes only before exit.
The physical backward test has velocity Lipschitz norm at most C M_j.
Its error over tau_j is at most

    C tau_j(1+M_j^(sigma/2)) ->0.

After exit the generator is exactly the full target. The same
conditional Dynkin calculation therefore yields, for all sufficiently
large j,

    E_Q[theta_j(s,Y_s,R_s)^2 | F_(s-tau_j)]>=b_*/2.       (RAD2.4)

This is an expectation under the entire pasted law, with the exit
jump retained. There is no conditioning on future cone survival.
The remainder estimate is valid on the live compact cone and is
zero after the append time, exactly the ASH4 mechanism.

## RAD3. Actual short-time increment control

Fix `0<beta<1`; since sigma>=1 this also gives beta<sigma. Under the
target, ordinary stable upper bounds imply the estimates below.
They also hold under the pasted Q, as follows directly from its
characteristics.

Before exit, q is uniformly bounded above on a fixed small-mark
interval. Off that interval its total rate and its beta moment are
uniformly finite: at the reciprocal pole the singularity has exponent
sigma-1>-1, and its tail is Cauchy, so beta<1 suffices. RMT2.6 gives
the uniform absolutely convergent drift

    b_q=int_(|z|<=1) z(q-a)nu.

For every smaller symmetric truncation radius delta, the remaining
drift is `int_(|z|<=delta) z(q-a)nu`, uniformly bounded; the target a
is even, so its contribution cancels. These properties remain true
after exit, where the row is the ordinary target a and its drift is
zero.

For a time increment h<=1, split jumps at delta=h^(1/sigma). The
centered smaller-jump martingale has expected quadratic variation
at most `C h delta^(2-sigma)`. The expected sum of beta powers of
the larger jumps is at most `C h delta^(beta-sigma)+C h`. The
remaining drift costs at most `C h^beta`. Since beta<1, subadditivity
of the beta power, the martingale square bound, and sigma>=1 yield

    E|R_(t+h)-R_t|^beta<=C h^(beta/sigma).              (RAD3.1)

The same estimates with a fixed truncation and the martingale maximal
inequality give

    E sup_(s0<=s<=S)|R_s|^beta<infinity.                (RAD3.2)

The constants are finite for each fixed deterministic initial
velocity (and uniform for bounded mixtures). Since Y'=R,

    E|Y_(t+h)-Y_t|^beta
                    <=h^beta E sup_(s0<=s<=S)|R_s|^beta. (RAD3.3)

These bounds use the exact actual reciprocal characteristics,
including the finite first-variation drift. They do not apply a
stable even-row estimate to the non-even reciprocal law.

## RAD4. Infinitely many active phase squares along actual paths

Choose one superfast increasing subsequence j_l so that

    n_(j_l)^beta tau_(j_(l+1))^beta
       +M_(j_l)^beta tau_(j_(l+1))^(beta/sigma)
                                                    <=2^(-l^2).

This depends only on the deterministic scales, not on the path or
the fixed terminal clock s. For this s set `a_l=s-tau_(j_l)` and
discard its finitely many indices before the starting time. Put

    T_l=theta_(j_l)(s,Y_s,R_s)^2,
    Z_l=cos(n_(j_l)Y_(a_(l+1))+m_(j_l)(s)R_(a_(l+1)))^2.

The coefficient m_j(s) is frozen at the terminal clock here; it is
not evaluated at the earlier approximation time. Since `|m_j(s)|<=M_j`,
the elementary beta-Holder bound for cos^2 and RAD3 imply

    sum_l E|T_l-Z_l|<infinity.                          (RAD4.1)

Let `G_l=F_(a_l)`. Then Z_l is G_(l+1)-measurable and the bounded
martingale differences `Z_l-E[Z_l|G_l]` have averages tending to zero
almost surely. This follows, for example, by convergence of the
square-integrable martingale series with coefficients 1/l followed
by Kronecker's lemma. Moreover

    sum_l E[|T_l-Z_l| | G_l]<infinity

almost surely, by Tonelli and RAD4.1. The conditional lower bound
RAD2.3 or RAD2.4 therefore gives

    liminf_(L->infinity) (1/L)sum_(l<=L) T_l>=b_*/2

almost surely (using the smaller common bound). In particular,
infinitely many T_l are at least b_*/4. This proves RAD1(1) for every
fixed s. Measurability of the clocks and paths and Fubini give the
same conclusion for almost every s simultaneously, almost surely.
No uncountable intersection of probability-one events is taken.

RMT2.4 now implies that, whenever the reciprocal state is in K,
the actual small-mark square, Hellinger and both entropy rates are
infinite at almost every such time: sigma>=1 and the displayed
infinitely many phase squares force divergence of the shell series.
The initial velocity is strictly inside K, so cadlag paths have a
strictly positive initial cone lifetime almost surely. Their rate
integrals over every positive horizon are therefore infinite. This
proves RAD1(2) for both Q and the coefficient functional evaluated
under the target P.

## RAD5. Elementary finite-mark likelihood separation of P and Q

For clarity, this step does not invoke a general converse Girsanov
theorem. It constructs separating events directly.

Take j0 large enough that the mismatch strips E_j(r) from RMT2 lie
in a fixed small-mark region where a and q are both between fixed
positive constants. For N>=j0 let

    B_N(r)=union_(j0<=j<=N) E_j(r).

The sets increase with N, are bounded away from zero for each finite
N, and have uniformly finite intensity for that N. Their dependence
on the prestate is Borel. Include only the predictable pre-exit
regime `1_(s<=kappa)` and put the proposed jump likelihood ratio

    gamma_N(s,z)=q/a on B_N(R_(s-)) before exit,
                1 otherwise.

Under the target P, the stochastic exponential L^N changing only
these finitely many strips is a TRUE positive martingale of mean
one. Indeed gamma_N is uniformly bounded above and below, and its
squared-intensity rate is bounded by a deterministic finite C_N.
The elementary stopped square/Gronwall argument gives L2 boundedness
on the finite horizon and hence the true martingale assertion.
No assertion about the resulting full coefficient class is needed.

On the canonical path space define its logarithm by the actual jump
sum and the compensator `int (gamma_N-1)a nu ds`. The SAME path
functional, evaluated under Q, has the decomposition

    log L^N_t = M^N_t+A_N(t),
    A_N(t)=int_(s0)^t 1_(s<=kappa) int_(B_N(R_(s-)))
                         [q log(q/a)-q+a]nu ds.          (RAD5.1)

Here M^N is the Q-compensated logarithmic jump sum. Because q/a stays
in a fixed positive compact interval on these marks, the elementary
scalar comparison

    q [log(q/a)]^2 <= C [q log(q/a)-q+a]

gives the PATHWISE bracket bound

    <M^N>_t<=C A_N(t).                                 (RAD5.2)

Every A_N is finite, continuous and increasing in t. It also increases
with N. RMT2's finite Jacobian background and RAD4 show

    A_N(S) ->infinity,        Q-almost surely.           (RAD5.3)

For K>0 stop at

    tau_(N,K)=inf{t:A_N(t)>=K} wedge S.

Continuity gives `A_N(tau_(N,K))<=K`, and the martingale is square
integrable after this stop. Hence

    E_Q|M^N_(tau_(N,K))|^2<=C K.

For sufficiently large N=N(K), RAD5.3 gives
`Q(A_N(S)<K)<=1/K`. On the complementary event the drift at the
stop is exactly K, so Chebyshev yields

    Q(log L^N_(tau_(N,K))>=K/2)>=1-C'/K.                (RAD5.4)

Under P, optional stopping of the true positive likelihood and
Markov's inequality give

    P(log L^N_(tau_(N,K))>=K/2)<=exp(-K/2).             (RAD5.5)

Choose K_l=2^l and an increasing sequence N(K_l) as above. The failure
probabilities in RAD5.4 and the probabilities in RAD5.5 are summable.
Borel--Cantelli makes the liminf of these likelihood-threshold
events have Q-probability one and P-probability zero. This proves
mutual singularity on the finite-horizon path space.

Every likelihood and stopping functional used only jumps and state
values up to the first exit from K. Thus the separating event can
be read from the stopped prefixes; the appended target was a device
to make the global conditional square tests legitimate. This proves
RAD1(3).

## RAD6. Scope and the remaining occupation question

This is a genuine actual-law strengthening of the raw boundary-cost
diagnostic. At and above the Cauchy order, the proposed reciprocal
comparison cannot be repaired into strict path-law equivalence for
these matched raw focal shells: the two path measures are singular.
The conclusion keeps fixed order, contrast and shell ratio, and does
not arise by sending ellipticity constants to zero or infinity.

It still says NOTHING by itself about whether the original spatial
spacetime occupation is AC, whether almost every original line has
an AC stopped hit law, or whether the corresponding classical PDE
has the target Holder estimate. Singular path measures can have
the same measure class for a low-dimensional observation. The target
P retains the BCS occupation bound; Q may or may not retain an
occupation comparison by another argument. The finite-first-mark-
variation structure in RMT remains available despite path singularity.

There is also no pair of immutable spatial tags, no original small
martingale-energy sharp family, and no classical counterexample here.
The next substantive interface is an occupation-specific comparison
or an actual occupation pathology for Q, rather than a further
attempt to recover the now-refuted strict path equivalence.
