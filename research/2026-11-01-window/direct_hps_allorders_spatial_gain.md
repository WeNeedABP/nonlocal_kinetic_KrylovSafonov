# Full spatial smoothing for superlacunary tied phase writes

Date: 2026-11-01. Author: `/root/direct_route`.
Status: proved deterministic frequency-path estimate and resulting
all-orders spatial Fourier bound; independent audit PASS in
`direct_hps_allorders_spatial_gain_audit.md` for HSG1--6.
This is a proper Fourier-support subclass, not the arbitrary-row target.

Sources: `direct_packet_spatial_reset_gain.md` (SRG), especially
SRG1--2 for the exact positive killed-frequency representation, and
`direct_packet_positive_majorant.md` (PPM) for domination of the
characteristic of an actual law with arbitrary initial probability.
The actual HPS family in `direct_hps_grouped_mode_recurrence.md`
is an application, not an additional assumption in the proof.

## HSG1. Statement and exact extra hypothesis

Work in one space and one velocity dimension. Let 0<sigma<2 and
choose 0<a<=sigma. Set

    m_j=2^(2^j),       k_j=floor(m_j^a),       j>=1.

Finite repetitions or small initial k_j do not matter. Consider the
packet class

    k(t,x,v,w)=a0+integral e^(i(nx+mv)) Gamma_(t,w)(dn,dm),
    ||Gamma_(t,w)||_TV<=epsilon<a0,

with the usual Hermitian symmetry and increment-even convention.
Assume that every Gamma_(t,w) is supported on

    S={+(k_j,m_j), -(k_j,m_j):j>=1}.                 (HSG1)

Its amplitudes may otherwise be arbitrary Borel functions of time
and mark. In particular no resonant mark localization is needed for
this result. Let q=epsilon/a0<1. For every h>0 and every P>0 there
is a constant C_P, depending on h,a,sigma,a0,q, such that every
actual characteristic in this class satisfies

    sup_(t>=h) |E exp(i xi X_t)|
                         <=C_P(1+|xi|)^(-P),       (HSG2)

on the time interval where the hypotheses hold. The bound is
uniform over the initial phase probability. Consequently each
positive-time spatial marginal has a bounded C-infinity density,
and every spatial derivative has a uniform bound for t>=h.

No joint phase density or velocity regularity is asserted. When
sigma>1 and 1<a<sigma, this theorem applies to HGR's actual HPS
coefficient, whose occupation is nevertheless carried by a set
with Lebesgue-null velocity sections. Thus phase singularity in
that construction coexists with very smooth spatial marginals.

## HSG2. Two probability costs retained from the exact representation

In the positive backward process, let Xi and Eta be the spatial
and velocity frequencies, and use elapsed backward time u. Start
at (Xi_0,Eta_0)=(xi,0), R=|xi|. Between accepted events,
Xi is constant and Eta'=Xi. Accepted writes lie in S. The total
event rate and the accepted rate obey

    lambda(Eta)=a0 c_sigma |Eta|^sigma,
    J(all)<=q lambda,       death>= (1-q)lambda.

Let N_H be the number of accepted events by horizon H=h, and set

    A_H=integral_0^H lambda(Eta_u)du.

The exact event-history calculation gives

    P(N_H>N)<=q^(N+1).                              (HSG3)

For fixed N and L, the survival likelihood relative to the
accepted-only trajectory measure gives

    P(survive H, N_H<=N, A_H>L)<=exp(-(1-q)L).       (HSG4)

As in SRG2, this statement is first made with a frequency cutoff
and an event-count cutoff. The accepted-only process need not be
globally nonexplosive. Every trajectory with at most N finite
writes is retained by a sufficiently large cutoff, so monotone
exhaustion proves HSG4. The killed process itself is nonexplosive
by HSG3. We will show that, for N,L proportional to log R and R
large, no surviving trajectory can satisfy both N_H<=N and A_H<=L.

## HSG3. Deterministic separation of high and low mode counts

Fix positive constants B_1,B_2 and let

    N=ceil(B_1 log(2+R)),      L=B_2 log(2+R).

Choose j to be the first index with

    k_j>=R/(2N).

For R large, j tends to infinity and

    N k_(j-1)<R/2,        R<=2N m_j^a,
    m_j=m_(j-1)^2,        N/m_(j-1)->0.             (HSG5)

The last assertion follows from
R<=2N m_(j-1)^(2a) and N=O(log R). In particular, for all
J>=j and sufficiently large R,

    N m_(J-1)<=m_J/8.                              (HSG6)

On a trajectory with at most N accepted writes, let c_i(u) be
the signed number of writes of mode i accumulated by time u.
Only finitely many c_i are nonzero and sum_i|c_i(u)|<=N. Define

    D(u)=integral_0^u Xi_s ds.

Exactly, including after every event,

    Xi_u=xi+sum_i c_i(u)k_i,
    Eta_u=D(u)+sum_i c_i(u)m_i.                    (HSG7)

Call a time high if some c_i with i>=j is nonzero; otherwise
call it low. These states are constant during each free flight.
At every low time,

    R/2<|Xi_u|<3R/2,
    |sum_(i<j)c_i(u)m_i|<=M:=N m_(j-1).            (HSG8)

Temporarily stop when |D| first reaches m_j/4. At any high time
before that stop, let J>=j be the largest index with c_J!=0.
Its integer coefficient has magnitude at least one. HSG6 gives

    |Eta|>=m_J-N m_(J-1)-m_j/4>=m_J/2,
    |Xi|<=R+N m_J^a.

Since a<=sigma and J>=j, the absolute transport per unit hazard
is bounded by

    |Xi|/lambda(Eta)
       <=C[R/m_j^sigma+N m_j^(a-sigma)]
       <=C N m_j^(a-sigma)=:E.                    (HSG9)

The fact that a<=sigma is used here to control every larger
mode by the first high mode. Replacing it by a<1+sigma in this
argument would be invalid: arbitrarily larger balanced excursions
could then have a growing transport/hazard ratio.

## HSG4. Bootstrap on accumulated transport

Suppose A_H<=L. Before the temporary stop, split

    D_H(u)=integral_0^u 1_high(s) Xi_s ds,
    D_L(u)=D(u)-D_H(u).

HSG9 gives |D_H(u)|<=EL. At low times the velocity frequency
therefore obeys

    |Eta_u|>=|D_L(u)|-EL-M.

Set p=1+sigma and g(z)=(|z|-EL-M)_+^p. The continuous
absolutely continuous function D_L has derivative Xi at low
times and zero at high times. Wherever g' is nonzero,

    |d/du g(D_L(u))|
        <=p |Eta_u|^sigma |Xi_u| 1_low
        <=C R lambda(Eta_u).

Integration from D_L(0)=0 gives

    |D(u)|<=2EL+M+(C R L)^(1/p).                  (HSG10)

Each term divided by m_j tends to zero:

    M/m_j=N/m_(j-1)->0,
    EL/m_j<=C N L m_j^(a-sigma-1)->0,
    (R L)^(1/p)/m_j
        <=(2N L)^(1/p)m_j^(a/p-1)->0.

Here a<=sigma<p. For large R, HSG10 is strictly smaller than
m_j/4. By continuity of D, the temporary stop never occurs.
Thus HSG9--10 hold throughout the whole trajectory up to H.
This argument allows arbitrary repetitions, opposite writes,
arbitrarily high modes, and their interlacing in physical time.

## HSG5. The remaining low flights force too much hazard

At high times, |Eta|>=m_j/2. Therefore their total duration is
at most

    C L/m_j^sigma=o(1).

The low times occupy at least H-C L/m_j^sigma, and have
|Xi|>=R/2. There are at most N+1 free flights in all. The exact
affine-flight lower bound from SRG4, followed by convexity of
the pth power, yields

    A_H>=c R^sigma
           (H-C L/m_j^sigma)^p/(N+1)^sigma.         (HSG11)

For N,L=O(log R) and fixed H>0, the right-hand side is much
larger than L. This contradicts A_H<=L. Thus that event is
empty for all sufficiently large R, depending on B_1,B_2,H
and the fixed structural constants.

Combining HSG3--4 consequently gives

    P(survive H)<=q^(N+1)+exp(-(1-q)L).             (HSG12)

Choose B_1 large enough that B_1|log q|>=P and B_2 so that
(1-q)B_2>=P; the case q=0 is the free law directly. Then HSG12
is O(R^(-P)). The initial probability has Fourier modulus at
most one, and surviving the whole backward interval requires
surviving its first H units, so PPM/SRG domination proves HSG2.
Integrability of |xi|^r times the bound for arbitrary P proves
the stated spatial C-infinity density by Fourier inversion.

## HSG6. Scope relative to the research target

This is a compatible-word all-orders upper bound: it uses one
fixed generator's tied frequency support throughout, and allows
every accepted-word length. It does not extrapolate fixed-order
logarithmic estimates. No fixed spatial-frequency cutoff and no
spatial-frequency moment bound is imposed.

The rigid ties and superlacunary gap are essential premises of
this proof. Arbitrary packets can include a spatial write with
an independently chosen velocity write, and the known order-one
reset examples then invalidate HSG7's domination argument. This
result therefore neither proves the arbitrary measurable-row
Holder theorem nor rules out a different coding construction.

## HSG7. Fixed bounded-jump truncation and arbitrary source weights

The same conclusion holds if the stable mark measure is truncated
to |w|<=W for one fixed W>0. Indeed, with

    lambda_W(eta)=a0 integral_(|w|<=W)(1-cos(eta w))nu(dw),

one has 0<=lambda(eta)-lambda_W(eta)<=C_W uniformly in eta.
The exact accepted-event count bound remains q^(N+1). The
deterministic proof uses the full hazard A=integral lambda, while
the killing likelihood supplies

    exp(-(1-q)integral lambda_W)
                         <=exp((1-q)C_W H)exp(-(1-q)A).

This fixed factor changes only the constant in HSG2. The actual
bounded-jump law has the same Fourier support and supplies global
second moments after bounded initial restriction, exactly as in
the inherited GMS likelihood reduction.

On every buffered time strip the uniform spatial L-infinity
density therefore pays the source estimate PSD3 of
`direct_pair_crossing_source_domination.md`:

    sup_(delta>0) nu_delta(F)
                  <=C_B ||r||_infinity rho(F)

for every Borel first-particle phase source F and every bounded
velocity patch. Thus this subclass supplies an actual
source-retaining pair-trace bound, including its bounded-jump
auxiliary law. No regularity of the source set is assumed.
