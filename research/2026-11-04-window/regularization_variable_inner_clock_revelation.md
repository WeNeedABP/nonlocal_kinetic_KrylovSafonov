# A small variable inner process can reveal an outer clock exactly

Date: 2026-11-04. Author: `/root/kinetic_regularization`.
Abbreviation: VCR. Status: proved conditioning calibration.
This is not an occupation-density counterexample, not a native-profile
counterexample, and not a refutation of the repository target.

Purpose: justify why the FIXED full-filtration inner compensator in AIC
cannot be replaced merely by a small quadratic-variation bound. Under
variable inner feedback, conditioning on the complete inner path can
destroy the ordinary-time density of an outer clock.

## VCR1. Actual construction

Fix d>=1, 0<sigma<2, and 0<c<1. Let the outer point measure be an
independent finite-rate marked Poisson measure with rate q>0 and a
nonzero even mark law. Let tau be its first jump time. In particular
tau has the absolutely continuous exponential law of parameter q.

Use an independent Poisson driving measure to construct an inner
compensated martingale W with predictable even jump compensator

    a_t nu_c(dw)dt,
    a_t=1+1_{t>tau},
    nu_c(dw)=1_{0<|w|<=c}|w|^(-d-sigma)dw.             (VCR1)

The use of t>tau gives a predictable left-continuous switching process
up to an immaterial value at the jump. Conditional on tau, this is an
additive inner process with deterministic time-dependent intensity.
Unconditionally it is an actual adapted feedback process. Its kernel
coefficient lies between one and two and remains increment-even.
All components can be taken with no simultaneous jumps.

## VCR2. Normalized small-jump counts recover the integrated intensity

For 0<r<c let

    Q_r=nu_c{r<|w|<=c}
       =(|S^(d-1)|/sigma)(r^(-sigma)-c^(-sigma)),
    N_r(t)=number of inner jumps by t with r<|Delta W|<=c,
    A(t)=int_0^t a_s ds=t+(t-tau)_+.                  (VCR2)

These counts are finite and measurable from the inner cadlag path.
Their compensated processes

    M_r(t)=N_r(t)-Q_r A(t)

are square-integrable martingales and satisfy, on [0,1],

    E|M_r(1)|^2=E[Q_r A(1)]<=2Q_r,
    E sup_(t<=1)|M_r(t)/Q_r|^2<=8/Q_r.                (VCR3)

Choose deterministic thresholds r_n down to zero so that Q_(r_n)=n^4,
for example

    r_n=[c^(-sigma)+(sigma/|S^(d-1)|)n^4]^(-1/sigma).

For every fixed eta>0, VCR3 and Markov's inequality make the sum of
the probabilities of
`sup_(t<=1)|M_(r_n)(t)/Q_(r_n)|>eta` finite. Borel--Cantelli, first for
rational positive eta and then by monotonicity, gives

    sup_(0<=t<=1)|N_(r_n)(t)/Q_(r_n)-A(t)| ->0
                                            almost surely.        (VCR4)

Thus the complete inner path determines A(t) for every rational t,
and its continuous extension determines it for all t in [0,1]. This
argument uses the actual compensated count; it does not presume a
strong law for a Cox process without checking its variance.

## VCR3. The outer time becomes measurable after inner-path enlargement

On the event tau<1,

    tau=inf{t in [0,1]: A(t)>t}

with the infimum interpreted through rational t. For tau>=1, the
path gives A(t)=t throughout the observed interval. Hence the full
inner path determines the outer first-jump time whenever it occurs
before one, and determines the no-outer-jump event on [0,1] otherwise.

Conditionally on that inner path, the outer first-jump law on tau<1
is therefore a Dirac mass. It has no ordinary-time density bounded by
a constant multiple of dt. The outer rate q was constant before the
initial enlargement. Its apparent conditional regularity has been
destroyed by the feedback information in the observed inner process.

This does not contradict AIC2. There the completed inner point measure
has a deterministic compensator relative to the FULL retained
filtration. VCR1's coefficient switches with the outer clock, so its
inner compensator is not deterministic in that filtration.

## VCR4. The revealing inner process has arbitrarily small variance

Its quadratic-variation trace rate satisfies

    tr(d<W>_t/dt)
       =a_t int |w|^2 nu_c(dw)
       <=[2|S^(d-1)|/(2-sigma)]c^(2-sigma).            (VCR5)

The compensated-jump isometry and Doob's inequality consequently give

    E sup_(t<=1)|W_t|^2<=C c^(2-sigma),
    E sup_(t<=1)|int_0^t W_s ds|^2<=C c^(2-sigma).     (VCR6)

Thus this exact pathwise clock revelation persists for every positive
c, even as the entire kinetic inner displacement tends to zero in
L^2. Infinite small-jump counts carry information that their integrated
second moment does not measure.

For the normalized row used in AIC, insert the factor
epsilon^(sigma-2) and replace c by c epsilon. The count normalizer is
multiplied by epsilon^(sigma-2), remains divergent as r->0, and the
variance bound in VCR5 is still C c^(2-sigma), uniformly in epsilon.

The calibration only rules out a particular conditional-freezing
inference. It makes no claim that the time-integrated spatial law is
singular, that a common current-space decoder reads this path statistic,
or that full native curvature budgets are insufficient. Those are
separate mathematical questions.

