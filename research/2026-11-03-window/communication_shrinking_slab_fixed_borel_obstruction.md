# A fixed Borel test separates normalized terminal occupations despite tiny residual noise

Date: 3 November 2026. Author: `/root/communication`.
Status: complete auxiliary proof candidate; independent audit requested.

This is a consequence and refinement of SRS, frozen at blob
`aa54c044fbf495b6b355afd07b5bd6f9cdceae55`. It concerns the small
physical residual construction, not the original sharp-profile family.
It keeps ONE field and ONE spacetime Borel test fixed while a terminal
observation slab shrinks. Thus it identifies a real distinction between
fixed physical occupation convergence and convergence uniform over
shrinking normalized time clocks.

## STS1. Assertion and exact scope

Use one fixed SRS construction with `0<sigma<2`, fixed T, eta,
physical cutoff epsilon, and starting cascade index N. Let pi be
normalized circle Lebesgue measure and define probability measures

    m_h(dt,dx)=h^(-1)1_(T-h<t<T) P(X_t mod 2pi in dx)dt,
    l_h(dt,dx)=h^(-1)1_(T-h<t<T) pi(dx)dt.                 (STS1)

There is ONE Borel set E in `(0,T) times circle`, independent of h,
such that

    m_h(E)->1,                 l_h(E)->0                  (STS2)

as h decreases to zero. If `mbar_h` is the analogous occupation of
the full additive stable kinetic reference with the same initial
phase distribution, then

    mbar_h(E)->0,
    ||m_h-mbar_h||_TV ->1.                                (STS3)

The initial phase can have the smooth compact full-phase density in
SRS7. The actual field has the fixed structural bounds of SRS and
differs from a deterministic additive row only through jumps of size
at most epsilon. E is fixed along h; a changing terminal classifier
is not used.

This does NOT give a positive-physical-time singular carrier. It does
not refute uniform absolute continuity of unnormalized occupation on
a fixed time horizon. Normalization by 1/h is essential. It also does
not establish any low-energy original profile or binary martingale
fidelity for this diagnostic law.

## STS2. The finite Fourier classifier

Keep SRS notation

    kappa=1+sigma,
    A=1+1/(2sigma),
    k_(j+1)=ceil(k_j^A),
    Delta_j=c k_j^(-sigma),
    t_j=T-[kappa sum_(l>=j) Delta_l]^(1/kappa).

Stage j occupies `[t_j,t_(j+1))` in physical time. Put

    F_n(x)=n^(-1) sum_(i=1)^n cos(k_i x),
    E_n={x mod 2pi: F_n(x)>=theta/4},
    theta=eta/8.                                         (STS4)

Under pi the summands are orthogonal, so

    pi(E_n)<=8/(n theta^2).                               (STS5)

During stage j the operational outgoing coordinate
`Y_t=X_t+(T-t)V_t` has circle density rho_j. By SRS12 and SRS23,

    rho_j <= C Q_(N,j-1),
    Q_(N,j-1)=product_(i=N)^(j-1)[1+theta cos(k_i x)],       (STS6)

with C finite independent of j and of the point in this stage.

For `n<=j-1`, the dissociated Fourier calculation gives under
`Q_(N,j-1)pi`

    E F_n=theta(n-N+1)/(2n),           when n>=N,
    Var(F_n)<=1/(2n).                                    (STS7)

The finitely many indices i<N have zero mean and zero cross
covariance with the remaining indices, by the same frequency
separation. Their variances are 1/2. Distinct active indices have
covariance zero because their product moment is theta^2/4.

For `n>=8(N-1)` the mean in STS7 is at least `7theta/16`.
Chebyshev at threshold `3theta/8` and the upper domination STS6
therefore yield

    P(F_n(Y_t)<3theta/8)<=C/(n theta^2),       n<=j-1.      (STS8)

No terminal density theorem is used; this is the explicit actual
finite-stage circle marginal from SRS.

## STS3. Two stages make the earlier Fourier factors visible in POSITION

Set `j=n+2`. The geometric tail bound for the stage lengths gives,
for every t in the j-th physical stage,

    T-t <=C k_j^(-sigma/kappa).

Since `k_(n+2)>=k_n^(A^2)`,

    k_n(T-t)<=C k_n^(1-A^2 sigma/kappa)
             =C k_n^(-1/(4sigma kappa)).                  (STS9)

The identity uses
`A^2 sigma/kappa=1+1/(4sigma kappa)>1`. Thus the first n
accumulated Fourier factors have spatial wavelength much LARGER
than the remaining ballistic offset `(T-t)V_t`, even though the
newest focusing frequency remains well inside the physical
small-jump cutoff as required in SRS18. There is no contradiction
between these two uses of distinct frequencies.

Fix `0<beta<min(1,sigma)`. The original full even stable upper row
gives

    E sup_(t<=T)|V_t|^beta<=C_(T,beta)(1+E|V_0|^beta).      (STS10)

For a direct proof, split marks at one: the compensated small-jump
martingale has bounded quadratic variation and its beta maximal
moment is bounded by Doob and concavity; the finite large-jump
part is paid by summing beta powers, since beta<=1 and beta<sigma.
All constants use the actual uniform upper row, not independence
of future coefficients.

By the Lipschitz bound for cosine,

    |F_n(X_t)-F_n(Y_t)|<=k_n(T-t)|V_t|.

Markov's inequality, STS9 and STS10 imply

    P(|F_n(X_t)-F_n(Y_t)|>theta/8)
       <=C theta^(-beta) k_n^(-beta/(4sigma kappa)).        (STS11)

Combining STS8 and STS11 gives uniformly over stage j=n+2,

    P(X_t mod 2pi in E_n)
       >=1-C/(n theta^2)
           -C theta^(-beta)k_n^(-beta/(4sigma kappa)).      (STS12)

All constants are finite for this one fixed construction. In
particular the right side tends to one as n tends to infinity.

## STS4. One Borel spacetime set and every shrinking terminal clock

Choose one fixed sufficiently large J and set

    E=union_(j>=J) ([t_j,t_(j+1)) times E_(j-2)).           (STS13)

This is Borel and independent of h. Ignore or define arbitrarily
its countably many time boundaries, which have no dt mass.
As t increases to T, its stage index tends to infinity. STS5 and
STS12 consequently give

    pi(E_t)->0,
    P((t,X_t mod 2pi) in E)->1,                            (STS14)

uniformly once t is sufficiently close to T. Averaging over
`(T-h,T)` proves STS2. More generally it proves the same result
for ANY deterministic probability time weights supported in
`(T-h,T)`, not just the uniform weight, because the two errors in
STS14 are uniformly small on that entire tail interval. Thus an
exponential terminal-slab time weight does not remove this
diagnostic concentration.

For the full additive stable reference, at physical time t its
position increment has characteristic function

    exp[-|xi|^sigma t^(1+sigma)/(1+sigma)].

For t>=T/2 its periodized density is bounded by one finite constant
C_(sigma,T), by its absolutely summable Fourier series. Convolution
with the initial projected position `X_0+tV_0` cannot increase this
upper bound. Hence

    P((t,Xbar_t mod 2pi) in E)<=C_(sigma,T) pi(E_t).

This tends to zero uniformly near T, proving STS3 with the SAME E.
This argument does not require a lower density estimate for the
actual process or a regularity theorem for a rough kinetic equation.

## STS5. Genuine fixed stops can be retained

For compact smooth initial data, the same upper moment argument
and transport give a finite beta moment of
`sup_(t<=T)(|X_t|+|V_t|)`. Given any delta>0, choose one finite
R large enough that the actual first exit tau_R from
`{|x|+|v|<R}` obeys `P(tau_R<=T)<=delta`.

The actual live occupation

    m_h^R(dt,dx)=h^(-1)1_(T-h<t<T)
                              P(t<tau_R,X_t in dx)dt

then gives to the real periodic lift of E at least
`m_h(E)-delta`, hence liminf mass at least `1-delta`.
The additive reference occupation, killed or not, gives vanishing
mass to the same lifted test within any fixed spatial compact.
The Lebesgue slice measure of that periodic test inside `[-R,R]`
is at most `C_R/(n theta^2)` during stage n+2 and tends to zero.
The exits are genuine stopping records; no endpoint is discarded
from a claimed martingale or generator identity. This subsection
only restricts a positive occupation measure to its actual alive
population.

Thus fixed spatial/velocity stopping alone does not supply a
uniform-in-h normalized occupation density. Any closing use of
such stops must also exploit the ORIGINAL PROFILE fidelity or
another structural feature absent from this focusing diagnostic.

## STS6. Implication for the current research route

SRS permits delaying all focusing into an arbitrarily short final
physical interval. Against bounded tests on a FIXED physical
horizon, this interval has correspondingly small occupation mass.
STS shows that its normalized terminal occupations can nonetheless
remain maximally separated from the additive reference, using one
fixed spacetime Borel test. A factor 1/h or an analogous pressure
weight is therefore mathematically material, even at genuine fixed
stops and even when the physical residual quadratic activity is
arbitrarily small.

Neither statement settles the original-profile own-chart pairing:
the SRS law has no asserted nontrivial immutable binary label,
small original-U receiving energy, or sharp two-anchor profile.
Those are precisely extra hypotheses a successful proof must use.
The unrestricted target remains unresolved by this note.
