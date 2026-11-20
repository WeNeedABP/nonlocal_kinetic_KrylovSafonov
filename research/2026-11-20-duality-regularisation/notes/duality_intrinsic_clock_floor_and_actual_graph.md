# Intrinsic positive-lag clock regularisation and actual-graph localization

Date: 20 November 2026. Author: `/root/duality_bridge`.

Status: auxiliary finite-window estimates supporting the ACTUAL
power-height rectangle. No artificial Gaussian floor, truncated physical
row, or new physical law is introduced. This note does not settle native
coarse communication.

## I1. A uniform positive-lag Gramian bound on a fixed physical window

Let S be the positive stable clock of index a=sigma/2 in (0,1), and fix
T<infinity and 0<epsilon<R<infinity. Define

    Sigma_(t,r)=int_(0,r](-u I_d,I_d)^T(-u I_d,I_d)dS_(t+u),
    0<=t<=T,  epsilon<=r<=R.                            (I1)

For each fixed interval J of positive length, S(J)>0 almost surely and
has all negative moments. The complete direct proof is H9 in
`research/2026-11-19-duality-regularisation/notes/mollification_full_phase_actual_clock_history_risk.md`,
Git blob `f6fc988984a0e66f1d371c4c5d73feb1272dadf9`: its Laplace transform
is exp(-c_J lambda^a), and the negative-moment Mellin integral is finite.

Take a fixed grid of mesh h=epsilon/64 on [0,T+epsilon], adding at most
one endpoint cell as needed. For every t in [0,T], the two relative
intervals

    t+[epsilon/8,epsilon/4],
    t+[3epsilon/4,7epsilon/8]

each contain a full grid cell of length h. Let Z_min be the minimum
of S(J) over ALL full grid cells needed here. This is a minimum over
finitely many fixed intervals, so Z_min>0 almost surely and

    E Z_min^(-m)<=sum_J E S(J)^(-m)<infinity,  m>0.       (I2)

Two relative times u_1,u_2 in the displayed intervals are separated
by at least epsilon/2. In the normalized coordinates (epsilon xi,eta),

    |-u_1 xi+eta|^2+|-u_2 xi+eta|^2
                          >=c(|epsilon xi|^2+|eta|^2).  (I3)

Average I3 against the normalized clock measure on one chosen cell
in each interval. Both masses are at least Z_min. Since r>=epsilon,

    Sigma_(t,r)>=c Z_min diag(epsilon^2 I_d,I_d)

simultaneously for every t in [0,T] and r in [epsilon,R]. In particular

    E sup_(t,r)||Sigma_(t,r)^(-1)||^m<infinity           (I4)

for every m>0, with constants depending on the FIXED epsilon,T,R.
Forecast shears M_r and their inverses have bounded norms on this fixed
r interval, so the same finite-window conclusion holds for Gamma_(t,r).
The scaling of these constants as epsilon decreases has not been hidden;
I4 is used only before taking any native fine-floor limit.

## I2. Why no extra Gaussian floor is required

The actual observation heat matrix on a current mark is

    C_s=b[Gamma_(t,r)+Q(1-s)D_r D_r^T],  b>0 fixed.

I4 makes it positive and controls all inverse Gaussian derivative
moments on the fixed finite window, even at s=1. Therefore smoothing
at positive native lag already supplies the needed observation
regularisation. Adding an arbitrary covariance floor is unnecessary.
In particular one need not add a floor whose time/shear derivative
would alter the exact signed rectangle or whose inverse-sheared
covariance would fail monotonicity in r.

There is also no need for an external output-population padding at a
bounded-height stage on ONE common incoming carrier. If

    1<=u_i<=1+tau M,

then `c_M<=F_p(u_i)<=1`, c_M=(1+tau M)^(-p)>0. The two output densities
under the same original base channel consequently satisfy

    c_M<=n0/n1<=c_M^(-1)                                (I5)

where the common raw output density is positive. This holds for the
arithmetic-height bridge because its conditional heights stay in the
same interval. Thus beta stays in a fixed compact subset of (0,1) at
that M, and the overlap has its ordinary smooth chain rule there.
The M-dependent constants are removed only in the source/energy-safe
limit of the actual semimartingale-height note. They are not asserted
uniform as M tends to infinity.

## I3. Honest graph localization preserves every original current

On the actual marked physical law, let

    sigma_N=inf{t:S_t>N}.

Stop the ALIVE law at this honest past-clock stopping time, and retain
the full crossing variance mark, its original endpoint and the entire
attached bridge before the exit removal. This is not the process formed
by deleting marks Q below a cutoff. In particular no convergence of a
truncated rough-coefficient process is presumed.

Before the crossing, the total filled operational clock length is at
most N. The crossing Q is finite almost surely and is kept in full. No moment
of the total clock length is asserted; stable clocks have infinite
first moments. Every remaining small mark is still present,
and the sum of its Q lengths is finite almost surely because the stable
clock has finite variation on finite physical windows.

The SLC Palm identity uses the predictable alive indicator
`1_{S_(t-)<=N}`; the crossing Q remains integrated in full. Native height
source tests keep their actual physical row and all receiving tails.
For bounded overlaps with first variations at most one, the terminal
removal allowance is at most

    2R P(sigma_N<=T)<=2R P(S_T>N),                     (I6)

which tends to zero. For example the elementary decomposition into
marks above N/2 and their truncated complement gives
`P(S_T>N)<=C T N^(-a)`: the large-mark probability is bounded by
`T nu((N/2,infinity))`, and Markov's inequality bounds the complement
by `(2T/N) int_0^(N/2)Q nu(dQ)`.
The constants are changed only by a non-unit original carrier mass
when one is used. Hellinger would require its own square-root continuity
allowance; I6 is the bounded-k assertion.

Here is the exact crossing-mark Palm verification. For a bounded
finite-band test Psi of the original strict past, distinguished mark,
actual endpoint and strictly future clock, SLC7 gives

    E sum_(t,Q in N) 1_(S_(t-)<=N) Psi(t,Q,past,W,future)
      =int dt nu(dQ) Pi(dn) 1_(S_(t-)(n)<=N)
           int K(n,dpast) P_(t,past,Q)(dw)
                               Psi(t,Q,past,w,n_|(t,infinity)). (I7)

Insertion at t changes neither S_(t-) nor the strict original history
law. Thus the indicator in I7 is independent of the distinguished Q,
including marks which make S_(t-)+Q exceed N. The signed height mean
therefore still integrates to the FULL original L u at every alive
sender. Omitting the crossing Q would destroy this exact statement.
After applying that full mark action, removal contributes exactly the
bounded exit allowance I6. Exhaust finite bands only after the signed
source compensation, or use Tonelli for nonnegative terms.

The observer always retains the COMPLETE original exogenous clock
through T+R, including its future after the physical alive law has been
removed. It is never constructed from a stopped clock. Hence I1--4 and
future-clock independence remain available under this past localization.
The stop only multiplies the incoming carrier by its predictable alive
indicator. No absolute expectation of S_T or the full crossing Q is
needed.

## I4. BV and the signed characteristic derivative

At a bounded classical height stage and a fixed original Q, the actual
semimartingale-height product equation
`duality_actual_semimartingale_height_bridge.md`, exact source
`9bfb5918afe47d56e99dd4c26581d91708f5ecf4`, makes the observed densities
BV in bridge fraction with values in L1. Its singular part, including any initial-germ disclosure, is a
nonnegative source. The common-carrier bound I5 supplies the ordinary
entropy chain, with exact positive secants at singular source jumps.

The current target is independent of r at every operational point.
Undoing M_r leaves the current centre `Z+E_v W_s` and heat matrix

    b[Sigma_(t,r)+Q(1-s)E_v E_v^T].

This is increasing in r. Therefore overlap risk is nondecreasing in r
not only at physical traces, but at EVERY fraction of every current
height bridge. Its r variation is bounded by its total mass bound.
Along `D=partial_eta-b0 partial_r`, the common future endpoint t+r is
constant. The appearance of clock mass at that future endpoint cancels
between the two derivatives; consumption of the current mark is exactly
the local mirror-copy action already present in the bridge equation.
The current physical height contributes P u, as recorded in the signed
rectangle.

At finite clock/height/space localization, I4 and finite total clock
variation justify these distributional/BV identities and Fubini on
fixed positive lag rectangles. For a direct construction one may
first verify the time/lag boundary formula with finite clock bands as
an IDENTITY of the same observed paths, including the omitted marked
increments as an explicit remainder; then let the band exhaust the
actual finite-variation clock. One must not erase that remainder or
identify a separate cutoff physical process with the original law.
For large marks one uses the exact integrated Gaussian derivative
bound `int_0^1 Q kappa_s ds=(2b)^(-1)log(1+bQ ell)`, not a nonexistent
first clock moment. This logarithm is nu-integrable. For small marks
the even-paired classical source is O(Q), and the same logarithm is
O(Q ell). The current term is integrable by Cauchy--Schwarz against its
actual positive source and this logarithmic Gaussian action. I4 then
provides the fixed-window inverse-Gramian moments needed when averaging
the full clock. These bounds, the actual source measure and the signed
original compensated height cancellation give the limiting identity. All nonnegative local Fisher/source terms use Fatou.

The resulting boundary identity is exactly R17 of
`duality_power_height_signed_rectangle.md`, source
`81734d6c6d83991c7add878a77ad7356a1baaf7e`. These observations supply
its finite-stage intrinsic regularisation and localization mechanisms;
they do not replace the later native approximation assumptions or its
strict quantitative history/coarse gate.
