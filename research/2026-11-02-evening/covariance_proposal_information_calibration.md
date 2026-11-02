# Accepted/rejected proposal information and a kinetic calibration

Date: 2 November 2026. Author: `/root/covariance_tests`.
Status: written auxiliary derivation, self-checked; independent review requested.
No classical counterexample to the exact target is claimed. The calibration in
CPI3 has a finite atomic jump generator and therefore omits the target's full
stable lower bound. CPI4 computes the exact cost of restoring that floor.

Exact target: `../../launch_message.txt`. Source snapshot:
`204ff674782a45cf76ccd7ee71fe865bb3a09700`. Inspected sources:

- BCI, `../2026-10-28-window/finite_annulus_binary_current_interface.md`,
  blob `285ea5ffaa043239b39d03eff8d15cad518e093a`.
- BRE, `../../binary_relative_entropy_power_probe_20261027a.md`,
  blob `098a23785ddeead9acd97cc3840f346f53a105fc`.
- FMC, `../../finite_scale_mixed_current_reduction_20261027a.md`,
  blob `4ac0802eb21c33818c6fdd9ceff8503a959f1e82`.
- SAP, `../2026-10-29-window/binary_signed_transform_response.md`,
  blob `cf9cc2863eadc05919a00c5d3bc6c1eb14897f81`.
- Strategy, `../2026-11-02-strategy/physical_martingale_mixing_strategy.md`,
  blob `ba4842aea00cb222ed7b4b74a46170a82018209b`.

## CPI1. Exact one-proposal information decomposition

Let I be binary, let O be an observation, and let k be a latent rate with
0<lambda<=k<=Lambda. Fix a deterministic receiving translation ell and a
proposal cap R>Lambda. Given the latent variables, generate an acceptance
bit B with probability k/R. It uses a fresh independent uniform variable.
The actual postproposal observation is O+=O+B ell; the permanent I does not
change. Define

    b(O)=E[I|O],   a(O)=E[k|O],   c(O)=Cov(I,k|O),
    b+(o)=E[I|O+=o],   delta b(O)=b(O+ell)-b(O).

All assertions below are valid for arbitrary standard Borel observations
for which addition by ell is measurable and invertible. No state density,
Markov property, or profile martingale is needed.

The accepted and rejected conditional means are exactly

    r1(O)=E[I|O,B=1]=b(O)+c(O)/a(O),
    r0(O)=E[I|O,B=0]=b(O)-c(O)/(R-a(O)).             (CPI1.1)

Set

    S=E[c(O)^2/(a(O)(R-a(O)))],
    D=E[(rB(O)-b+(O+))^2],
    C=E[(b+(O+)-b(O+))^2].

All three are finite and nonnegative. S is information gained by observing
the acceptance bit at the old observation; D is information lost by erasing
that bit after shifting; C is the gain from refitting the predictor to the
new observation law. With H(O)=E[b(O)^2], one has the exact identities

    H(O+)-H(O)=S-D,
    (1/R) E[k(2(I-b(O)) delta b(O)-(delta b(O))^2)]
                   =S-D-C.                         (CPI1.2)

Proof. Conditional variance of rB given O is

    (a/R)(c/a)^2+((R-a)/R)(c/(R-a))^2
                         =c^2/[a(R-a)].

Thus E[rB^2]-E[b^2]=S. Given B, the map O to O+ is invertible, so
E[I|O+,B]=rB(O). Conditional orthogonality after forgetting B gives
E[rB^2]-E[(b+)^2]=D. Finally the quadratic prediction identity gives

    E[2I b(O+)-b(O+)^2]=E[(b+(O+))^2]-C.

Subtract the analogous optimal old score and condition on the acceptance
coin. Its conditional accepted probability is k/R, producing CPI1.2.
Both acceptance and rejection are retained; no future branch is replaced
by a frozen translation.

For comparison, the BCI current itself completes the square exactly:

    2c delta b-a(delta b)^2
                =c^2/a-a(delta b-c/a)^2.            (CPI1.3)

Consequently its positive part is bounded by the acceptance-information
budget c^2/a. CPI1 does not pay that budget by original profile error.
Indeed CPI2 and CPI3 show that it can persist when that error is zero.

The identities apply separately to every mark of a fixed finite proposal
measure, and then may be integrated. At infinite activity one must first
establish the needed finite quantities; CPI1 does not authorize exchanging
an infinite mark limit with any entropy or prediction limit.

## CPI2. Exact four-state same-law test

Take the actual continuous-time chain Z=(I,J) in {0,1}^2. I is immutable.
J flips at rate Lambda when J differs from I, and at rate lambda when J=I.
The rate is a function of the full state, so both populations share ONE
state generator. Start with equal labels and Pr(J=I)=q, where 1/2<q<1.
Observe O=J. Symmetry keeps J uniform, and initially

    b(0)=1-q,  b(1)=q,
    a=Lambda(1-q)+lambda q,
    c(0)=q(1-q)(Lambda-lambda),  c(1)=-c(0).

The exact frozen BCI current per unit physical time is

    T=(2q-1)[Lambda(1-q)-lambda q].                  (CPI2.1)

For q=3/4 this is (Lambda-3lambda)/8. In particular lambda=1,
Lambda=5 gives T=1/4>0. The exact physical profile M=I is a state function
and a martingale with E|M_T-I|^2=0 and no receiving profile increments.

This is also the actual observed information derivative. The success
probability solves q'=Lambda(1-q)-lambda q, and
Hcentered=(q-1/2)^2. Hence Hcentered'=T. The positive contribution is paid
by a real increasing physical-time information face, not by profile error.

This finite state test refutes only an abstract assertion that the frozen
coefficient-covariance current is always controlled by terminal profile
error plus nonpositive terms. It has neither kinetic transport nor a full
stable kernel, so by itself it does not challenge the target theorem.

## CPI3. Convolution-compatible kinetic finite-proposal calibration

The same obstruction persists with actual kinetic transport, a smooth
classical profile, and full additive convolution observations.

Work in d=2, on all x,v in R^2. Fix L>0 and epsilon>0. Define

    Uepsilon(v)=(1+cos(pi v1/epsilon))/2,
    J(v2)=(1-cos(pi v2/L))/2,
    kepsilon(v)=lambda+(Lambda-lambda)
                   [Uepsilon(v)+J(v2)-2 Uepsilon(v)J(v2)].

This is smooth, lambda<=kepsilon<=Lambda. Use the genuine kinetic process

    dX=V dt,
    L_atom phi(v)=(kepsilon(v)/2)
          [phi(v+L e2)+phi(v-L e2)-2phi(v)].          (CPI3.1)

Both proposals have equal rate, so the atomic increment measure is even.
There are no jumps in v1. Consequently Uepsilon is an exact bounded smooth
classical solution of the homogeneous kinetic equation with this generator,
and Uepsilon(V_t) is constant along every path.

Take X0=0. Let I,J0 be binary, with equal I, equal J0, and Pr(J0=I)=q.
Set V1,0=epsilon(1-I), V2,0=L J0. Then Uepsilon(V_t)=I for every t.
The coefficient is Lambda at the two mismatching initial states and lambda
at the matching states, exactly as in CPI2.

For an explicit observation, add independent product centered Gaussian
noise to every x and v coordinate. Give v2 standard deviation r and v1
any fixed positive standard deviation (one may take r in every coordinate
and first let epsilon tend to zero at that fixed r). The posterior at t=0
is independent of the observed x. In the limit epsilon->0 its velocity
posterior is

    br(y2)=[(1-q)+q Rr(y2)]/[1+Rr(y2)],
    Rr(y2)=exp[L y2/r^2-L^2/(2r^2)].                (CPI3.2)

In particular 1-q<=br<=q. Couple observations as y2=LJ0+rG, with a
standard normal G. As r->0, almost surely br(y2) tends to 1-q if J0=0,
and to q if J0=1. The same conclusion after the inward receiving shift
is the opposite value. After the outward shift it remains the old value:

    J0=0:  br(y2+L)->q,     br(y2-L)->1-q;
    J0=1:  br(y2-L)->1-q,   br(y2+L)->q.             (CPI3.3)

The BCI integrands are uniformly bounded by a structural constant. Dominated
convergence therefore gives the sequential limit of the TOTAL two-mark
current at physical time zero:

    lim_(r->0) lim_(epsilon->0) T_atom(0;r,epsilon)
       =(2q-1)/2 [Lambda(1-q)-lambda q].            (CPI3.4)

For q=3/4, lambda=1, Lambda=5 this limit is 1/8. Thus there are strictly
positive finite r and epsilon for which T_atom(0)>=1/16, while the original
profile terminal error is EXACTLY zero for every terminal time.

Here is the passage epsilon->0, without relying on a discontinuous label
identification. At every positive r the observation density is a finite
strictly positive Gaussian mixture. Its numerator and denominator converge
pointwise as the two v1 locations coalesce, and the ratios lie in [0,1].
Coupling the Gaussian samples and using the bounded BCI integrand gives
convergence of the current. The functions Uepsilon remain smooth for each
positive epsilon; only the auxiliary limit has collapsed labels.

For fixed positive r,epsilon the actual prior and its labeled submeasure
are weakly continuous in physical time under CPI3.1. Their Gaussian
convolutions and posteriors converge uniformly on compact observation
sets, and the observation laws are tight on compact time intervals. The
bounded current therefore is continuous at t=0. Hence it is positive on
some genuine interval [0,t0], and its integrated positive contribution is
not paid by terminal profile error. No assertion of a structural uniform
lower bound on t0 over all observation parameters is needed or made.

At time zero the physical transport contribution to the observed information
is zero: the posterior is independent of x, because X0 is deterministic and
the Gaussian observation is a product. Differentiating the finite-mixture
quadratic perspective at t=0 therefore gives H'(0)=T_atom(0)>0. The real
physical-time face can increase despite exact profile martingality. The
finite jump and Gaussian-convolution densities justify the differentiation
by their integrable first generator derivative; no rough posterior chain
rule is invoked.

A more general observation variant is useful for the strategy. Replace the
Gaussian product by any strictly positive continuous approximate-identity
convolution, including a kinetic stable copy with its phase coordinates.
For fixed h first let epsilon->0. The posterior then is a convex combination
of the two constants 1-q and q. As h->0, the observation distinguishes the
two distinct remaining phase atoms; the receiving inward shift exchanges
them. At the unshifted source, the limiting conditional covariance is
+/-q(1-q)(Lambda-lambda) and a=Lambda(1-q)+lambda q. If

    2q(1-q)(Lambda-lambda) >= a(2q-1),               (CPI3.5)

then EVERY limiting outward increment has nonnegative BCI contribution,
because it lies between zero and the corresponding inward increment.
Condition CPI3.5 is strict for q=3/4, lambda=1, Lambda=5. The inward marks
alone supply the positive lower limit in CPI3.4, though equality for the
outward marks is specific to the displayed Gaussian calculation. The
approximate-identity assertion follows equivalently from vanishing Bayes
error for two separated atoms; applying the same noise to the receiving
atom gives the required shifted test. This statement concerns the current;
it does not discard the kinetic-copy transport commutator.

The calibration is a finite atomic proposal model. It does NOT satisfy the
Lebesgue-density stable ellipticity bounds in the exact target. In particular,
no noise moves the high-frequency v1 profile. CPI4 makes that omission
quantitative instead of concealing it in a small-jump remainder.

## CPI4. Exact stable-floor cost and terminal-error test

Let 0<sigma<2 and add an independent isotropic stable floor with generator

    L_floor phi(v)=kappa int_R^2 [phi(v+w)-phi(v)]
                                 |w|^(-2-sigma)dw,

using symmetric principal value. Set

    J_(2,sigma)=int_R^2 (1-cos w1)|w|^(-2-sigma)dw,
    aepsilon=kappa J_(2,sigma) (pi/epsilon)^sigma.

The defining integral is finite and strictly positive: near zero its
integrand is O(|w|^(2-2-sigma)), and at infinity the kernel is integrable.
Scaling and evenness give exactly

    L_floor Uepsilon(v)=-(aepsilon/2) cos(pi v1/epsilon).
                                                        (CPI4.1)

The atomic part remains zero on Uepsilon. Thus preserving the stationary
profile requires forcing of L-infinity size aepsilon/2, which diverges as
epsilon^(-sigma). More generally, at a profile maximum v1=0 every
nonnegative additional jump kernel contributes nonpositively, so any full
stable lower bound alone imposes at least this source cost. A coefficient
choice cannot cancel it at the maximum.

Alternatively retain the homogeneous equation and use its exact backward
martingale profile on [0,T]:

    M_t=1/2+(1/2) exp[-aepsilon(T-t)]
                         cos(pi V1,t/epsilon).           (CPI4.2)

Only the floor changes V1, so its one-dimensional characteristic function
is known directly from the generator eigenvalue. For the same two initial
labels, cos(pi V1,0/epsilon)=2I-1. Therefore the exact terminal prediction
error is

    E|M_T-I|^2
      =3/8-(1/2)exp(-aepsilon T)
                         +(1/8)exp(-2^sigma aepsilon T). (CPI4.3)

To check it, expand (cos(pi V1,T/epsilon)-(2I-1))^2/4. The first cosine
moment is (2I-1)exp(-aepsilon T); its square moment is
[1+exp(-2^sigma aepsilon T)]/2. The atoms in e2 have no effect on either
moment. For fixed positive T and kappa this error tends to 3/8 as
epsilon->0. Thus the exact-profile finite-proposal calibration does NOT
survive restoration of the stable floor while keeping a sharp terminal
label and bounded forcing.

This is a diagnostic for the proposed method, not a lower bound for every
possible target profile or every two-anchor family. It shows that the
missing physical small-jump contribution is load-bearing and can carry
precisely the otherwise persistent between-label information cost.

## CPI5. Consequence and next executable obligation

The honest proposal record decomposes the frozen current into acceptance
information, record erasure and predictor-refitting terms. Its acceptance
information can be strictly positive even for an exact state-profile
martingale on a genuine kinetic finite-proposal evolution. Physical
transport, convolution and terminal martingale error alone do not remove
that term. The full stable lower bound is the missing structural input in
this calibration and destroys its high-frequency invariant profile at the
explicit rate epsilon^(-sigma).

To close the strategy one must quantitatively use that original floor,
together with the actual common-time/two-anchor geometry, to pay the
continuation/readout-face combination in FPR3--4. Merely adding a rejected
proposal score pays actual Delta U, already covered by SAP; it does not
turn conditional coefficient covariance into Delta U. The fixed-annulus
reduction remains valid as a CURRENT reduction, while any proof of its
new estimate must still retain the full physical generator.

