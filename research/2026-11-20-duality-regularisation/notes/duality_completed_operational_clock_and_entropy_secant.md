# Completing the activity clock: actual entropy currents and impulse secants

Date: 20 November 2026. Author: `/root/duality_bridge`.
Identifier: **OCC34**.
Status: proved fixed-classical-stage, fixed-box, positive-age
completion. It closes JOC's nonlinear current passage after
retaining an operational curve at physical-time concentrations.
It does not identify an ordinary bounded-row limiting process or
remove the full-height source multiplier.

Complete inputs: JOC34
**caa7e70b251666cd3386f5acb97bc6f6c1a44b48**, independently
audited at **692fda131673adb08cc0078103a27d54b6621dbf**;
KVC34 **0d6ed1f763eed074e3edb7b51440e6dca69327f8** and audit
**6d803c605fd4214322f42dfec3825732b43edadd**; KAB34
**b88122786d7bc91edce5396bae95fadb0e4fb1ba** and independent
audit **221d49c536f117b139c49670d577065d32da18b5**; DCC34
**813ea29d621ab081a8ae44ffb27cabaed1ffaf48**; corrected FHC34
**4e89321a2d1c99c9826a5cf43dd8fa05b2bf1a82**. The simpler
dual-C2 equicontinuity argument below was independently suggested
by `/root/native_challenge` during the clock construction.

## 1. Fix the experiment and retain every physical receiver

Fix ONE classical pair of full nonnegative fields F_i, one live
source box D with |v|<=V_*, one earlier physical horizon T<T_*,
and a positive observer age lower bound e. Consider a sequence
of the actual DCC near-optimal finite-upper-row laws. Their
annuli may exhaust all nonzero marks and U_n may tend to infinity.
Their true exits are retained. Assume the source box was chosen
so each live cohort mass stays at least m_*>0 on [0,T].

Write

    gamma(r)=r^2/(1+r^2),
    Lambda_n(dt)=sum_i int mu_i^n(t,dz)
                              int q_i^n gamma(|w|)nu(dw)dt,
    Xi_n=sum_i Xi_i^n,

where Xi_i^n is the literal receiving exit measure, projected
onto time when used as a clock. JOC/KAB give

    Lambda_n([0,T])+Xi_n([0,T])<=C,
    sup_n int_(|w|>R) dt mu_i^n q_i^n nu ->0 as R->infinity.
                                                               (O1)

The true receiving exit measures are uniformly tight as well.
All constants may depend on this fixed classical box and e.
The original full-height constraint is used only through its
already proved exit tightness; no unproved density is assumed.

## 2. Define a common completed activity clock

Put

    a_n(t)=t+Lambda_n([0,t])+Xi_n([0,t]).              (O2)

Choose one S larger than every a_n(T). Use the generalized
inverse t_n(s), 0<=s<=S, and freeze it at T after a_n(T).
Then t_n is nondecreasing and 1-Lipschitz.

At a time atom of Xi_n, insert the whole interval
[a_n(t-),a_n(t)] with t_n(s)=t. At finite U_n there is no atom
of physical jump intensity at a deterministic time. Such an
exit atom is therefore continuous killing. The live population
jump is exactly removal of its receiving boundary measure.
Fill this interval by LINEAR removal of that measure, separately
in each cohort and with the common interpolation fraction.
Denote the resulting completed live curves by mu_i^n(s).

Push the weighted physical mark flux to this new clock, retaining
source z, radius r, and direction omega. Denote it by Gamma_i^n.
Push the continuous part of the true exit measure similarly,
and spread each exit atom through the linear-removal interval.
Continue to call the result Xi_i^n. No receiving phase is changed.
By construction, as positive measures on [0,S],

    dt_n+sum_i |Gamma_i^n|+sum_i |Xi_i^n|<=ds.        (O3)

Equality holds before padding, apart from immaterial endpoint
conventions. In particular every transformed flux has a bounded
time density. A burst may remain, but it occupies a real interval
of the new clock rather than a collapsed physical-time atom.

## 3. Uniform compactness of the entire completed marginal curve

For f in C_b^2 on phase space,

    |delta_w^2f|<=C ||f||_(C_b^2) gamma(|w|).

The exact killed forward equation, including the linear-removal
pieces, is

    d<mu_i^n,f>
      =<mu_i^n,v.grad_x f>dt_n
        +(1/2)int [delta_(r omega)^2f/gamma(r)]dGamma_i^n
        -int f(z_exit)dXi_i^n.                       (O4)

Thus the curves are uniformly Lipschitz in the dual-C_b^2 metric

    d_2(mu,nu)=sup_(||f||_(C_b^2)<=1)|<mu-nu,f>|.     (O5)

The velocity factor in the transport term is bounded by V_*.
On the fixed source closure, d_2 metrizes narrow convergence of
subprobabilities; smooth bounded tests approximate continuous
tests on that compact and include a test for total mass. This
space of measures is compact. Arzela--Ascoli therefore supplies
a subsequence with

    t_n ->t uniformly,     mu_i^n ->mu_i uniformly in d_2.
                                                               (O6)

Equivalently the marginal convergence is uniform in any bounded
transport metric on the fixed compact with a cemetery point.
The limit is Lipschitz in d_2. This is a completed occupation
curve, not an assertion of path-space convergence.

The measure bounds O1--3 supply weak limits Gamma_i,Xi_i after
retaining r=0 and its direction. They obey O3 in the limit.
At zero radius the integrand in O4 is defined by

    delta_(r omega)^2f/gamma(r) ->omega^T D_v^2f omega.

The resulting positive matrix measure is kept. Passing O4 gives
the exact completed linear forward equation, with dt the
Lebesgue--Stieltjes measure of the Lipschitz function t(s).

## 4. The actual nonlinear tests now converge on the flux clock

First fix one positive observer age h. The outputs are the
actual common observation of mu_i^n(s), with the same kernel
as in DCC. Compact-shift comparability and m_*>0 bound each
output below by a fixed positive reference density. Relative
kernel derivatives on the source compact make the output and
its quadratic posterior locally Lipschitz in d_2. Backprojection
then gives, for every fixed available derivative order k,

    phi_i^n ->phi_i uniformly in s with values in C_b^k.  (O7)

The same statement holds for the full age-integrated test

    Phi_i^n(s)=int_e^(H-zeta t_n(s)) phi_(i,h)^n(s)dh,

on the nonempty wedge, extended by zero after its closure.
The changing age face is deterministic and Lipschitz. No test
of an ordinary-time limiting density has been substituted for
the actual tests inside a burst.

Take k at least 3, or use uniform continuity of the second
derivatives on compact sets. Then

    delta^2 Phi_i^n/gamma ->delta^2 Phi_i/gamma

uniformly on compact source/mark sets, including r=0. For large
marks the tests and their differences are bounded; O1 controls
the tail. It follows that the complete nonlinear current passes:

    (1/2)sum_i int [delta^2 Phi_i^n/gamma]dGamma_i^n
       ->(1/2)sum_i int [delta^2 Phi_i/gamma]dGamma_i. (O8)

The true test sink also passes, because Phi_i^n converges
uniformly on all phases and Xi_i^n is tight. This is precisely
the passage which ordinary L1(dt) convergence in JOC could not
justify. The additional object is the completed curve, not a
claim that the old ordinary-time convergence was stronger.

## 5. Exact completed entropy chain and finite burst secants

Let

    Ecal(t,mu)=int_e^(H-zeta t)
                M(K_h mu_0,K_h mu_1)dh,
    M(a_0,a_1)=int a_0a_1/(a_0+a_1).

Its first variations are the actual Phi_i above. The same
positive reference density proves a quadratic Taylor remainder
bounded by C d_2(delta mu)^2 on this compact family. Applying
the scalar chain rule to time partitions of the Lipschitz
completed curve therefore gives

    d Ecal
      =[partial_t Ecal+sum_i<mu_i,v.grad_x Phi_i>]dt
        +(1/2)sum_i int [delta^2 Phi_i/gamma]dGamma_i
        -sum_i int Phi_i(z_exit)dXi_i.               (O9)

The explicit derivative includes the true moving upper-age face.
For a single fixed-age observation that term is absent. Linear
removal at an exit atom yields its full nonlinear entropy secant
by integrating Phi along the removal segment; it is not replaced
by an endpoint derivative. The common baseline, diffusion at
zero mark, and all original receiving exits remain in O9.

On a completed interval [a,b] on which physical t is constant,
the entire physical transport/age term vanishes. Thus its entropy
change is EXACTLY its completed flux current minus its true test
sink. This is a finite-population secant, even when the original
physical interval has length zero in the limit.

## 6. Near-optimality fixes the sign of the impulse residual

For DCC let tau_n be exact dual minimizers, with a subsequence
tau_n->tau. On the controlled annulus put

    R_i^n=delta^2 Phi_i^n-tau_n chi(t_n)delta^2 F_i.

The exact interval-support gap for its near-optimal actual row is

    Gap_n=(1/2)sum_i int dt mu_i^n int_A
       [(U_n-q_i^n)(R_i^n)_+ +(q_i^n-ell)(R_i^n)_-]nu.

As in NCB's elementary support identity, near-optimality and
the vanishing constraint violation give Gap_n->0. This does
not identify the penalty multiplier with the exact dual one.

On all original marks, including the fixed-ell exterior,

    (1/2)sum_i int q_i^n(R_i^n)_- mu_i^n nu dt
       <=(ell/2)sum_i int (R_i^n)_-mu_i^n nu dt+Gap_n. (O10)

The analogous localized inequality holds on every clock set,
with its local gap bounded by the total Gap_n. At this ONE fixed
classical stage,

    sup_(t,z in source compact) int |delta^2F_i|nu<infinity,

and the fixed-age tests have a uniform original-mark envelope.
Therefore the first measure on the right of O10 is at most
C dt_n. This constant need not be uniform in the native stage.

Pass first on compact mark sets, retaining r=0; then use
nonnegative exhaustion. The negative residual measure in the
completed limit satisfies

    (1/2)sum_i int [(delta^2 Phi_i-tau chi delta^2F_i)_-
                          /gamma]dGamma_i <=C dt.   (O11)

In particular, on the set where dot t(s)=0, the completed flux
has NONNEGATIVE residual:

    delta^2 Phi_i-tau chi delta^2F_i>=0
                      for Gamma_i-almost every such point. (O12)

This includes possible diffusion at zero radius. It does not
extend ordinary-source contact to every receiving centre.
At ordinary source time DCC instead supplies its familiar
nonpositive residual. The two signs have different carriers and
are both retained; they are not pointwise contradictory.

## 7. A useful source-sensitive impulse inequality without a tail equality

Define the LIVE height mass, which only samples the fixed source
compact,

    Hlive_n(s)=sum_i int F_i(t_n(s),z)mu_i^n(s,dz).

It converges uniformly to Hlive. A bounded smooth extension of
F_i off the source compact shows that these live masses and their
limits are Lipschitz on the completed clock. This does not replace
the original F_i in any physical source or receiving identity.

At each finite stage, the exact chain for

    G_n=Ecal_n-tau_n chi(t_n)Hlive_n

has physical-time terms bounded by C dt_n, residual flux R_i^n,
and true sink -(Phi_i^n-tau_n chi F_i)Xi_i^n. Since F_i>=0,
tau_n>=0 and chi>=0, its unbounded receiving height part is
FAVORABLE in a lower bound. Drop only that positive term, use
O10, and then pass the bounded test sink and the live masses.
The result is the distributional inequality

    d[Ecal-tau chi Hlive]>=-C dt-dS_Phi,
    dS_Phi=sum_i int Phi_i(z_exit)dXi_i>=0.          (O13)

Thus on every physical-time plateau [a,b],

    Ecal(b)-Ecal(a)-tau chi(t)[Hlive(b)-Hlive(a)]
                             >=-S_Phi((a,b)).       (O14)

With no true exits on that completed interval, the entropy minus
its actual live-height price is nondecreasing. O14 keeps the real
source multiplier and gives a quantitative finite secant. It does
not pretend the impulse is source-free.

No equality of unbounded full-height source fluxes was needed:
their separate receiving tails may still carry a positive defect.
The bounded-extension device proves only the regularity of the
LIVE mass; the sign in O13 comes from the ORIGINAL F_i and its
literal true exit term before taking the limit.

## 8. Remaining obligations

The completed curve resolves a specific concentration problem.
It does not yet prove that its source-centre contacts are closed
under every fair tree, identify a global dynamically optimal
costate for DCC's frozen-current selector, or produce native
cohort communication. The fixed native stage, positive observer
age, full source price, and all sink terms are essential.

A next legitimate comparison may use O9 and O14 along actual
completed bursts, or combine them with GOC's separately proved
global control program after rederiving its own resources.
Deleting the completed curve, or importing its current into a
different law, would reopen exactly the gap repaired here.

## 9. Positive fixed-age multipliers remove the receiving-height tail defect

This strengthening was independently identified by
`/root/native_challenge` during the audit of the exact preceding
version **00ca8c8d69c7c57954f6e8772efe6ddb138201f8**, now
preserved in `versions/duality_completed_operational_clock_00ca8c8d.md`.
That version was independently audited at
**4cce56902316b02f1288c5b1226b4aa82b7cd87b**.

The additional complete input is DCF34
**94b58556ca6c8c85d3df0687d1bb46b78b743668**, Sections F1--F2.
At a fixed positive age with the negative gate, it proves

    tau_n>=tau_e>0.                                (O15)

Its argument only uses the actual source occupation bound:
the trial q=k on |w|<rho and q=ell elsewhere costs at most
C_e rho^(2-sigma)+C tau rho^(-sigma) int F_I dmu dt.
Optimization in rho gives a vanishing lower error as tau tends
to zero, contradicting the fixed negative gate. Thus no hard
height killing is introduced. On the earlier horizon also
chi>=Delta>0.

At this ONE fixed classical field, the integrable receiving
envelope gives

    sup_n sum_i int dt mu_i^n int_(|w|>R)(R_i^n)_-nu
                                                  ->0 as R->infinity.

Apply the localized support-gap bound O10 on these same tail
marks. Since Gap_n->0,

    lim_(R->infinity) limsup_n
       sum_i int dt mu_i^n int_(|w|>R)q_i^n(R_i^n)_-nu=0. (O16)

This is stronger than a bound on the unweighted tail. No
uniform-integrability conclusion is obtained by discarding the
actual row in this step.

The elementary pointwise inequality

    tau_n chi (delta^2F_i)_+
                             <=(delta^2Phi_i^n)_++(R_i^n)_-

and O15 pay the positive actual height curvature on large marks.
The first term has a bounded test and is paid by JOC's actual
large-mark rate tightness. The negative height curvature is
bounded by 2F_i(source), hence by a fixed constant on this source
box. Therefore

    lim_(R->infinity) limsup_n
       sum_i int dt mu_i^n int_(|w|>R)q_i^n|delta^2F_i|nu=0. (O17)

On bounded marks the normalized paired F_i integrand is continuous,
including its Hessian at r=0. O17 consequently upgrades weak
flux convergence to convergence of the complete controlled
paired-height current, with no unbounded-tail defect.

The TRUE exiting height is uniformly integrable as well. For
|w|>2V_* both paired receivers exit, and evenness gives

    int q F_i(z+w)nu
          =(1/2)int q delta_w^2F_i nu+int q F_i(z)nu

on a centered tail. Nonnegativity of the receiving heights and
O17 bound all sufficiently large exit-velocity tails; the
source-radius shift in |v+w| is harmless. Continuous exits have
bounded receiving phase. Thus the actual measures F_i Xi_i^n
have uniformly vanishing receiving tails and pass against the
completed clock. No exit value is clipped.

## 10. Exact full stopped-height impulse identity

Under O15--17 the controlled height chain passes exactly:

    d Hlive
       =sum_i<mu_i,(partial_t+v.grad_x)F_i>dt
        +(1/2)sum_i int [delta^2F_i/gamma]dGamma_i
        -sum_i int F_i(z_exit)dXi_i.                (O18)

Time dependence of the fields is evaluated at the actual t(s).
At a physical-time plateau it is constant. Combining O18 with
O9 gives the exact finite secant

    Delta[Ecal-tau chi Hlive]
       =(1/2)sum_i int_plateau [R_i/gamma]dGamma_i
         -sum_i int_plateau [Phi_i-tau chi F_i]dXi_i. (O19)

Equivalently, on that plateau define Hstop by adding to Hlive
the true exiting height accumulated during the plateau. Then

    Delta Ecal-tau chi Delta Hstop
       =(1/2)sum_i int_plateau [R_i/gamma]dGamma_i
                            -int_plateau dS_Phi
       >=-int_plateau dS_Phi.                      (O20)

The nonnegative flux residual is O12. Unlike the earlier
one-sided passage, O19--20 retain the COMPLETE stopped receiving
height price, including rare far exits. They are therefore
compatible with the literal finite-tree source telescope rather
than an unpriced live-population reset.

The original rough source row remains a different identification
issue. Although the controlled L_qF pairing and true exits now
pass, narrow convergence of the actual marginals does not by
itself identify their product with the merely Borel L_kF. That
ordinary-time original-source occupation must retain its actual
numerical/measure limit unless a separate regularity argument
identifies it. It is absent on a physical-time plateau, so this
does not weaken the exact impulse identities O19--20.

All strengthened conclusions remain at the fixed classical stage
and positive observation age. Uniformity in the native stage or
identification of global receiving contact has not been proved.
