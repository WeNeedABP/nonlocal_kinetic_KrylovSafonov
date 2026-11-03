# Fast first births: global deletion control for binary pair products

Date: 3 November 2026. Author: `/root/alternative_mechanism`.
Status: complete auxiliary derivation, independent audit requested.
This is a global transfer estimate for a born population's OWN binary
pair products. It is not a lift of an arbitrary age flag through an old
chart, and it does not make the complete original pressure small.

## FBP1. Exact population and a faster legal channel

Use NIB's ONE original law P and its exact N-block conditioned law Q_N
on a fixed interval [a,b] of positive original age. Write ell=(b-a)/N,
nu=q/ell, p=1-exp(-q), c_N=p^N. The deterministic uniform-ball channel
has radius r satisfying r^sigma=lambda |B_1| ell/(2q), lies below half
the original row, and is conditioned to have an event in every block.
Assume c_N>=1/2. All immutable labels, actual profile paths and genuine
fidelity deaths are retained.

Let B_t be the indicator that the current block's FIRST actual channel
event has occurred by t. It resets to zero at the next left edge. Extend
B=1 outside [a,b] when discussing global distributions. At each block's
right edge B=1 almost surely under Q_N. The designated source is an
actual event; its true postphase is used.

NIB2.3 gives the exact total unborn time mass

    tau_N:=E_QN integral_a^b (1-B_t)dt
        =(b-a)[1/q-exp(-q)/p] <=(b-a)/q.              (FBP1.1)

There is no reason to restrict q to logarithmic growth. In this note
take q=N^a0 with a fixed a0>0, for all sufficiently large N. Then both
the global law distance delta_N and the total EXTRA source mass m_N
in NIB tend to zero faster than any negative power of N. Original
channel events are still part of the unchanged original row K.

## FBP2. A block prefix pressure estimate with uniform constants

Work in the scalar PAP/BCI setting. Take independent copies of Q_N and
use D=X-X', W=V-V', psi(v)=atan(v). At every block left edge, PTC and
NIB3.2 give a uniform positive-age position concentration bound. The
full velocity maximal tail is inherited directly from the bounded
whole-path likelihood c_N^(-1)<=2.

Inside one block, the selected law has at most one designated source
per path, an even residual row K-j before it, and the original row
after it. All designated marks have radius at most one fixed constant.
The BCI bounded-product argument therefore gives a conditional future
potential uniform in N,q and the remaining position observation g:

    A=integral g(D)(V-V')[psi(V)-psi(V')]dt,
    E[A_end-A_S | F_S] <=C.                            (FBP2.1)

In the genuine opposite-original-label fidelity-surviving scope, GCR/UCR
gives the same statement with C_K for

    A=integral g(D)|W|dt.                              (FBP2.2)

This statement is not made for same-label linear clocks. The possibly
large source hazard is never bounded; at most two actual distinguished
jumps enter the pair formula. For the residual row, upper stable bounds
and evenness remain; its lower row is at least half the original floor.

Apply PAP's first-velocity-exit localization only on a deterministic
prefix of length d<=ell. Positive-age left concentration and the same
conditional potential give, with PAP's beta and
gamma=beta sigma/(beta+sigma)>0,

    limsup_(width(g)->0) E[A_(s+d)-A_s] <=C_K d^gamma.
                                                               (FBP2.3)

For the monotone pressure clock the constant is independent of K. The
source parameters that varied in the old fixed-channel PAP statement
have been checked explicitly here: bounded left-law likelihood, bounded
source marks, even stable residual, and one designated source per path.

## FBP3. The missing born pairs have small GLOBAL pressure

Put H_t=1-B_t B_t', the indicator that at least one path is unborn in
the current block. Let d=ell L/q, with 1<=L<=q. Before s+d use the
whole prefix clock. After s+d, H_t can be positive only if H_(s+d)=1,
an event measurable at that actual prefix endpoint. By NIB2.3,

    Q_N tensor Q_N(H_(s+d)=1) <=2 exp(-L)/p.

The conditional future clock estimate at s+d consequently gives

    limsup_(width(g)->0) E integral_block H_t dA_t
               <=C_K[(ell L/q)^gamma+exp(-L)].        (FBP3.1)

There is no h-dependent division by the probability of this rare event.
The original conditional potential is applied to its indicator. Summing
the N nonnegative block integrals is now legitimate and gives

    limsup_(width(g)->0) E integral_a^b H_t dA_t
           <=C_K N[(ell L/q)^gamma+exp(-L)].          (FBP3.2)

Choose L=2 log N and q=N^a0 with

    a0>1/gamma-1.

Then the right side is bounded by

    C_K[(log N)^gamma N^(1-gamma(1+a0))+N^(-1)] ->0.
                                                               (FBP3.3)

This is a genuine macroscopic estimate for the DELETED unborn pairs.
It does not assert that the pressure of all born pairs is small. Taking
q only comparable to log N would not make this particular sum vanish.

## FBP4. Restricting BOTH factors avoids the arbitrary-tag term

Let mu_t be the full genuinely fidelity-surviving binary mixture under
Q_N and let mu_t^B be its restriction by B_t. Make one common position
observation and form, separately for each of these populations,

    N=[[P_psi,-m_psi],[-j,rho]],
    h_<zeta=(rho_<zeta,j_<zeta),
    h_(I,<zeta)=(rho_(I,<zeta),j_(I,<zeta)).

The matrix and the current in a product always come from the SAME
population. Their exact symmetric pair expansion is bilinear in two
independent copies. Therefore

    N h_(I,<zeta)-N^B h_(I,<zeta)^B

has precisely the pair multiplier 1-B B'. Its binary algebra is still
BCI's ordinary binary algebra: the average-tag term is paid by monotone
pressure and the difference term by |I-I'||W|. No |B-B'||W| term is
introduced, because BOTH factors were restricted together before forming
their product. The same assertion holds for the uncolored product.

Consequently, on any fixed physical spatial compact and threshold strip
|zeta|<=L0, FBP3 proves a variation estimate

    ||N h_<zeta-N^B h_<zeta^B||
      +||N h_(I,<zeta)-N^B h_(I,<zeta)^B||
        <=C_(K,L0) N[(ell L/q)^gamma+exp(-L)]          (FBP4.1)

in the lawful common-observation limit. With the SAME physical receiver
function U bounded by B0, multiplication gives the same estimate, times
1+B0, for the discrepancy

    N[h_(I,<zeta)-U h_<zeta]
      -N^B[h_(I,<zeta)^B-U h_<zeta^B].                (FBP4.2)

The threshold-straddling estimate is in the ORIGINAL velocity variable,
as in PAP13. Common time observation is removed in BCI's fixed-spatial-
width order. Every term is bounded by the positive clocks before that
passage. The estimate includes genuine fidelity killing by restriction.

By contrast, N h_(B,<zeta), with N formed from the full population, is
a different product. Its same-color |B-B'||W| term is not paid here.
Likewise neither formula compares inverse coordinate maps of two charts.

## FBP5. Small ordinary horizontal difference and signed source cancellation

The ordinary horizontal difference is even simpler. Its density mass
on a threshold compact is at most C_(L0) tau_N. For its absolute velocity
flux on a fixed physical position compact, use any LVM local q0-moment
with q0>1, transferred to Q_N by its bounded likelihood. Holder gives

    E_QN integral (1-B_t)|V_t|1_(X_t in compact)dt
                                  <=C tau_N^(1-1/q0).
                                                               (FBP5.1)

Thus the horizontal current of the born population approaches that of
the full population in local physical variation. This assertion alone
does not compare full renormalized vertical currents.

For a separate exact source statement, temporarily omit fidelity killing
and write mu^U=mu-mu^B for the unborn phase measure. The full conditioned law has
the small EXTRA phase source S_extra from NIB2.2. Once a path is born,
its in-block row is exactly K, so the born law has only its actual first
birth POSTphase sources and its reset deaths, denoted S_B. Distributionally,

    (partial_t+v dot grad_x-L_K^*) mu^U=S_extra-S_B.
                                                               (FBP5.2)

This is the difference of two actual weak equations. In particular, for
every fixed compact smooth phase test phi, all endpoints included through
the extension B=1 outside [a,b],

    <S_B-S_extra,phi>
       =E_QN integral (1-B_t)
            [partial_t phi+V_t dot grad_x phi+L_K phi]dt,
    |<S_B-S_extra,phi>|
       <=E_QN integral (1-B_t)
            |partial_t phi+V_t dot grad_x phi+L_K phi|dt
       <=C_phi tau_N <=C_phi(b-a)/q.                 (FBP5.3)

The displayed test sign is the negative formal adjoint of the forward
operator on the left of (FBP5.2). For compact smooth
phase tests the transport factor is bounded because the velocity support
is compact; the original even stable upper row uniformly bounds L_K phi.

The total variation of S_B may be order N. Equation (FBP5.3) is signed
weak cancellation between true reset deaths and true source arrivals,
not a small total-variation source clock. It does not license replacing
MC's clock, which uses full source variation, by this weak bound. A further
chart or current interface is needed to exploit the cancellation there.

## FBP6. Precisely what this does and does not transfer

With a fast enough deterministic channel, a born population can retain
the global physical binary pressure products of the original law up to
a vanishing error, even though its born indicator is history dependent.
The mechanism is simultaneous restriction of both factors, plus positive-
age localization of the small missing prefixes. Combining FBP4 with NIB6
also compares these products to those of the original unconditioned P.

The result does not estimate the common limiting product favorably.
It does not turn the source reset total variation into a small clock,
does not lift an arbitrary tagged subcurrent in a pre-existing chart,
and does not identify EWR's nonlinear copy posterior current with any
of these physical products. Those remain concrete mathematical debts.

## Sources and versions

* NIB: `alternative_near_identity_block_conditioning_and_current_transfer.md`,
  04b48a7b0b0181166032b649127b8db50910bbad; exact probability/compensator
  formulas and whole-law transfer used here.
* PAP: `root_positive_age_full_tail_pressure_decay.md`,
  a647e4ba5665a03d624542c73d6998209e75d812; first-exit localization reused
  after the varying-channel premises were checked in FBP2.
* BCI: `../2026-11-02-evening/copy_bounded_moment_binary_current_interface.md`,
  6df7a4e034721f2202fc7cced87ae58b2c8909b8; same-population binary pair
  algebra and observation order, read in full.
* GCR: `../2026-11-02-evening/copy_good_slab_crossing_restart_and_caps.md`,
  72799dea76fafcb9f7b5ecb7fc4a7c8cc463beef; actual conditional restarts.
* UCR: `../2026-11-02-evening/root_uniform_crossing_restart_without_velocity_stop.md`,
  ef151b6dc274e24aa4acc1c7bd1acc4ced13b291; uniform incoming-velocity count.
* LVM: `../2026-11-02-evening/trace_actual_local_velocity_moments.md`,
  40797f3c3ec8a4a9f71d73bba2a8ce2d14f80878; local positive velocity moment.
