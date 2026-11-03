# Frequent original sources with a near-identity path-law change

Date: 3 November 2026. Author: `/root/alternative_mechanism`.
Status: complete auxiliary derivation, independent audit requested.
This note constructs a source-selected law arbitrarily close to the ONE
original law, computes its extra compensator exactly, and transfers the
complete signed EWR spatial copy current with an error uniform in the
lower copied horizon. It does not identify that copy current with a
mass-coordinate current or prove a favorable sign or communication.

## NIB1. Original law and a deterministic small-mark channel

Let P be one conservative adapted kinetic law on [0,T], with X'=V,
immutable initial binary label I, and predictable even full row

    lambda |w|^(-d-sigma) <= K_t(w) <= Lambda |w|^(-d-sigma),
    0<sigma<2.

The row may depend arbitrarily on the entire allowed past; no strong
solution or state density is used. The initial phase support is bounded.
Take a fixed interval [a,b] inside [0,T], partitioned into N blocks of
length ell=(b-a)/N. Choose q>=1, set nu=q/ell, and let Gamma_r be uniform
probability on the increment ball B_r, where

    r^sigma=lambda |B_1| ell/(2q).                         (NIB1.1)

The finite even channel j=nu Gamma_r satisfies j(w)<=K_t(w)/2 pointwise.
It can be marked inside the original jump measure, retaining the full
original law. Its marked point process has the deterministic compensator
nu dt Gamma_r(dw). Thus its times form a rate-nu Poisson process with
independent increments relative to the original enlarged filtration.
This follows, for example, by the conditional exponential martingale of
the finite counting process. Determinism of the compensator is material.

Write E_k for at least one channel event in block k, E=intersection E_k,
p=1-exp(-q), c_N=p^N, and

    Q_N=P(. | E),      dQ_N/dP=1_E/c_N.                    (NIB1.2)

The event E has probability c_N conditionally on the sigma field at a.
Consequently Q_N agrees with P on that entire left history, including I.
The full-path total-variation distance in the sup-event convention is

    delta_N=TV(P,Q_N)=1-c_N <= N exp(-q),
    ||dQ_N/dP||_infinity=c_N^(-1).                       (NIB1.3)

All source marks have size at most r, but this observation is not used
to assert terminal density, Borel overlap, or a limit of actual processes.
The original process, including ALL marks outside this channel, remains.

## NIB2. Exact conditional hazard and the small EXTRA source measure

On a current block [s,s+ell], let u=t-s. Before its first marked channel
event, conditioning on block success changes the channel rate to

    nu_hat(t)=nu/[1-exp(-nu(s+ell-t))].                   (NIB2.1)

After that first event the row is the full original K. Before it, the
unselected row K-j is unchanged. Future block success probabilities are
deterministic and cancel in the conditional intensity. Therefore the
complete Q_N row can equivalently be written

    K_t(w)+1_unborn(t) kappa(t) Gamma_r(w),
    kappa(t)=nu/[exp(nu(s+ell-t))-1].                    (NIB2.2)

This is an identity for compensators, not a bounded-rate estimate near
the right edge. The additional rate diverges there. It is nevertheless
integrable against the actual unborn population. Under Q_N, in each
block,

    Q_N(unborn at t)=[exp(-nu u)-exp(-q)]/p,
    kappa(t) Q_N(unborn at t)=nu exp(-q)/p.              (NIB2.3)

The expected extra source measure consequently has CONSTANT time mass
nu exp(-q)/p in the block. Its total mass on [a,b] is exactly

    m_N=N q exp(-q)/p.                                  (NIB2.4)

The original selected channel may produce order Nq events; these are
already in K and are NOT counted as introduced sources. Only the excess
in NIB2.2 is additional.

An actual first event can carry an extra-source mark with conditional
probability

    kappa(t)/nu_hat(t)=exp(-nu(s+ell-t)) <=1.             (NIB2.5)

This marks at most one extra event per block. Equivalently one can split
the Q_N compensator into its original K part and its positive excess by
predictable mark-dependent thinning. Both constructions retain the true
postjump value. Hence the extra-source POSTvalue measure is a genuine
positive submeasure of the actual first-event POSTvalue measure.

At every stopping time inside a block, at most one future extra event can
occur in that block. Each later complete block has conditional expected
extra count q exp(-q)/p, independently of the incoming physical history.
Thus the conditional expected future extra count is at most

    1+m_N.                                               (NIB2.6)

This bound concerns extra events, not all designated first events. It can
be used in bounded-test product formulas. A crossing estimate requiring
further row or fidelity hypotheses must still check those hypotheses.

## NIB3. One logarithmic choice controls the whole macroscopic interval

Take q=c log N with one fixed c>1, for sufficiently large N that q>=1.
Then

    delta_N<=N^(1-c) ->0,
    c_N^(-1) ->1,
    m_N<=C_c (log N) N^(1-c) ->0,
    r^sigma=C_(lambda,d,b-a)/(N log N).                 (NIB3.1)

Thus all N blocks have a designated actual event, while the global law
change and total introduced source mass tend to zero. Conditioning N
blocks at a fixed success probability would NOT have these properties.

At the left edge s_k of block k (counting the first block as k=0),

    Q_N|F_(s_k) = [1_(E_0 intersection ... intersection E_(k-1))
                      /p^k] P|F_(s_k).                 (NIB3.2)

The left law is exactly original only for k=0. Its density is at most
c_N^(-1) for all k. A positive-age PTC concentration bound therefore
passes to every left law with this one uniformly bounded factor. There
is no hidden p^(-N) blowup in the logarithmic choice.

Every nonnegative path functional F obeys

    E_QN F <= c_N^(-1) E_P F.                           (NIB3.3)

In particular original martingale endpoint fidelity, stopped prediction
errors, quadratic variation, and genuine death probabilities transfer
as estimates. This does not say that the original profile remains an
exact martingale under Q_N. For an original bounded classical martingale
profile M_t=U(t,X_t,V_t), |M|<=B, its additional drift has total expected variation at most
2B m_N. If its original quadratic variation has expectation Delta, a
second bound is

    E_QN integral |extra drift| dt
                      <=sqrt(m_N Delta/c_N).            (NIB3.4)

Indeed the extra squared jump energy is a positive subpart of the total
Q_N jump quadratic variation; apply Cauchy--Schwarz in the extra source
measure and then NIB3.3. Use stopping and this finite majorant before
passing through any right-edge hazard singularity. The bounded-profile
bound is available without a quadratic-energy estimate.

For the scalar uniform-ball source, BVW's exact hinge inequalities give
total vertical connector mass m_N r^2/6 and derivative variation m_N r/2.
The associated bounded original-U work costs at most

    C (B+1) m_N [r^2 ||partial_zeta phi||+r ||phi||].    (NIB3.5)

Here r is the channel radius and zeta is the receiver threshold. Assume
|U|<=B on the tested receiver compact. These are unnormalized physical
connector estimates. Rescaling a shrinking connector into a common
macroscopic receiving chart is a separate, unpaid step.

## NIB4. Binary noisy information is Lipschitz in the path law

For any probability law mu of (I,Y), I binary, write its color measures
mu_0,mu_1 and define

    E(mu)=integral [dmu_1/d(mu_0+mu_1)]^2 d(mu_0+mu_1).

For nonnegative numbers a0,a1, the perspective F=a1^2/(a0+a1) has

    partial_(a0) F=-b^2 in [-1,0],
    partial_(a1) F=2b-b^2 in [0,1], b=a1/(a0+a1).

Integrating along the segment between two pairs of color densities,
with respect to a common dominating measure, proves

    |E(mu)-E(eta)| <= ||mu-eta||_var.                   (NIB4.1)

The value at (0,0) is zero and the segment formula follows by a positive
denominator regularization if needed. The norm on the right is total
mass variation, twice the sup-event distance for probability laws.

Apply the same independent additive copy to P and Q_N. Data processing
does not increase total variation. At every physical time t and every
positive copied horizon h, BOTH joint-phase and spatial-only information
therefore satisfy

    |E_Z^P(t,h)-E_Z^QN(t,h)| <=2 delta_N,
    |E_X^P(t,h)-E_X^QN(t,h)| <=2 delta_N.               (NIB4.2)

For t<=a the two information functions agree exactly. No observation
score, conditional density lower bound, or small copied horizon rate is
needed for this comparison.

## NIB5. Exact transfer of the complete EWR spatial copy current

Use the same reflected additive stable copy as EWR and LVM, and write
D=partial_t-partial_h. For each of the two laws define its OWN posterior,
observed flux, and covariance Q=p_X Cov(I,O_v | O_x). Let

    w(t,h)=exp[-A(t+h)], A>0,
    W_w^P(h0,H)=lim_(Rout->infinity)
        integral_[0,T]x[h0,H] integral 2 w chi_Rout grad b_X^P dot Q^P,

and identically for Q_N. The limit is the signed spatial-cutoff convention;
absolute global current integrability is not asserted.

LVM's positive local observed q-moment bounds transfer from P to Q_N by
NIB3.3, using the same independent copy. The pathwise identity X'=V and
immutable label survive conditioning. Consequently LVM4's spatial
continuity, convolved perspective chain rule, and vanishing spatial
entropy-flux boundary all hold for Q_N as well. This does NOT require its
added velocity rate to have a structural pointwise upper bound. Only the
already dominated positive path-moment estimate is used here.

For both laws the exact four-face identity is thus

    W_w(h0,H)=B_w(E_X),                                 (NIB5.1)

with B_w defined in EWR1.1, retaining every actual physical and copied
horizon face. Since the initial physical faces agree, NIB4.2 yields

    |W_w^P(h0,H)-W_w^QN(h0,H)|
        <=(2 exp(-AT)+4) delta_N/A
        <=6 delta_N/A.                                 (NIB5.2)

The estimate is uniform in 0<h0<H, including h0 depending on the sharp
profile parameter. Spatial-cutoff limits are taken first at positive h0
for each law, as prescribed by EWR. There is no factor h0^(-1), N, or
1/ell. It compares the WHOLE signed currents, not their local integrands.

The exact initial-risk block in EWR is also unchanged, since Q_N and P
agree on the initial joint law. Thus a proved favorable bound on this
Q_N copy current would transfer to the original necessary EWR current.
What is not proved here is any such favorable bound, nor an equality of
this current to Q_N's own mass-coordinate chart work.

## NIB6. A related physical pair-product stability estimate

Here take the scalar bounded-moment pressure setting of BCI and PAP on a
fixed finite physical interval. Let A_g be a nonnegative pair clock under
P tensor P with the BCI conditional future potential C_0, uniformly in
the common position observation g. The Khasminskii iteration gives, for
one structural theta>0,

    E_(P tensor P) exp(theta A_g) <=2.                  (NIB6.1)

The same statement applies to a sum of monotone pressure and genuinely
surviving opposite-color linear clocks, with the stated GCR/UCR clearance
and stopping hypotheses; constants then depend on the fixed fidelity K.

Let D_N=1_E/c_N. For any signed marked pair functional F whose absolute
value is at most C_F A_g, its change of expectation is bounded by
E[|D_N D_N'-1| C_F A_g]. The bad-pair probability is
epsilon=1-c_N^2<=2 delta_N. On the good pair the density is c_N^(-2).
Exponential tails give

    E[A_g 1_bad] <=(epsilon/theta)[1+log(2/epsilon)].

On the good pair use E A_g<=C/theta. Therefore, for delta_N<=1/2,

    |E_(QN tensor QN) F-E_(P tensor P) F|
           <=C C_F delta_N log(e/delta_N).             (NIB6.2)

The estimate is uniform in g. Apply exact BCI symmetric pair algebra on
any fixed threshold compact, retaining the SAME actual fidelity stopping
functional on both laws. It follows that the physical signed products
N h_<r and N h_(I,<r), and their combination with a bounded physical
receiver U(t,x,r), have variation differences at most

    C_(K,L,B) delta_N log(e/delta_N)                   (NIB6.3)

after spatial observation and in its lawful observation limit. The clock
potential used in this proof is the ORIGINAL-law one; no new arbitrary
tag potential is assumed. The equality is polynomial in the two observed
law moments, so the change-of-measure argument applies before taking
their product. The underlying mark/threshold integral is precisely the
one paid by BCI's pressure/straddling bounds.

This is a statement in physical coordinates with common fixed tests.
It does not compare two inverse charts or their receiver compositions.
Those involve law-dependent test functions and need their own argument.

## NIB7. Exact scope and the unresolved global step

The construction removes an exponential global likelihood cost from
frequent source selection. It pays its introduced source measure and
transfers the original EWR current without any small-copy-horizon loss.
It also preserves positive-age left-law concentration with bounded
constants on every block.

PAP may consequently be applied on each block after checking its bounded
forced-mark and conditional-potential hypotheses in this new selected
law. A bound C ell^gamma on each of N blocks still sums to
C N ell^gamma, which diverges as ell decreases because gamma<1. Neither
NIB5 nor NIB6 changes that arithmetic. A genuine global current estimate
must exploit cancellation, extra-source mass m_N, or another additive
quantity. Original full-row jumps cannot be charged to m_N: that number
counts only the excess introduced by conditioning.

Likewise, the many small actual source events are not a structural common
macroscopic receiver. The radius r tends to zero; obtaining a favorable
receiving-log contribution or an actual common part still requires a new
argument. No Holder estimate or counterexample follows from this note.

## Exact source versions

* EWR, `../2026-11-02-evening/root_exponential_rectangle_current_reduction.md`,
  eef042befe06f2fde5a5e206bba7b154bb39a08b, fully read; exact four-face and
  signed spatial-cutoff conventions retained.
* LVM, `../2026-11-02-evening/trace_actual_local_velocity_moments.md`,
  40797f3c3ec8a4a9f71d73bba2a8ce2d14f80878, fully read; NIB5 uses LVM3--4.
* BCI, `../2026-11-02-evening/copy_bounded_moment_binary_current_interface.md`,
  6df7a4e034721f2202fc7cced87ae58b2c8909b8, fully read earlier this window.
* GCR, `../2026-11-02-evening/copy_good_slab_crossing_restart_and_caps.md`,
  72799dea76fafcb9f7b5ecb7fc4a7c8cc463beef, fully read earlier this window.
* UCR, `../2026-11-02-evening/root_uniform_crossing_restart_without_velocity_stop.md`,
  ef151b6dc274e24aa4acc1c7bd1acc4ced13b291, fully read earlier this window.
* BVW, `../2026-11-02-evening/copy_ball_source_original_profile_vertical_work.md`,
  66125a0cf98f6a1cb2d527af75f5b072eef5fa71, fully read; the scalar
  hinge formulas E_r=(r-|threshold-u|)_+^2/(4r), mass r^2/6 and derivative
  variation r/2 were independently integrated here.
* PAP, `root_positive_age_full_tail_pressure_decay.md`,
  a647e4ba5665a03d624542c73d6998209e75d812; independent audit in
  `alternative_audit_positive_age_full_tail_pressure.md`.

All newly displayed probability, compensator, information-Lipschitz and
four-face comparison calculations above are elementary derivations on
the stated original law. Source references do not upgrade their scope.
