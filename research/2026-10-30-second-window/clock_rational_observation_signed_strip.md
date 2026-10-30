# A current-velocity rational observation gives an actual signed strip bound

Date: 2026-10-30. Author: `/root/operational_clock_rectangle`.
Status: complete auxiliary estimates and signed fixed-terminal identity;
independent audit requested. Uniform conversion to the physical diagonal
is the remaining gate. There is no remaining incoming-history leverage
loss in the modified observation used in THIS note.

Inputs: SDK/UMR/EWB's exact actual bridge, NAC's reduced non-A clock,
RFV's rational moderation, and CBT's Gaussian covariance characteristic.
The rational observation is kept in the CURRENT physical velocity
direction. It is not the fixed terminal-direction observation of RFV3--5.
Its additional physical transport current is retained exactly.

## RAC1. One observation with a uniformly bounded velocity score

Fix R>0 and

    p_R(v)=(d+1)c_d R^3/(R^2+|v|^2)^((d+3)/2).

At current physical time s, observe phase through a Gaussian covariance
S and independently through p_R in velocity only. The covariance S
contains the positive base covariance e I; it may be singular in pure
velocity at the terminal endpoint. The combined kernel is nevertheless
strictly positive and smooth there. One may first add an auxiliary
positive velocity covariance and then let it decrease to zero.
The combined convolution kernel is

    K_S=gamma_S * (delta_0(dx) p_R(v)dv).

The Gaussian may be NAC/CBT's clock-dependent future covariance. It
must be the SAME before and after an A jump, which it is because that
covariance uses only the non-A clock. Let L_R=(d+3)/(2R). Since
|grad log p_R|<=L_R, positivity and convolution give

    |grad_v K_S|<=L_R K_S.                              (RAC1)

Every positive mixture f observed through K_S therefore satisfies
|grad_v log f|<=L_R. For the fixed-terminal old/recent pair m,n,
with r=n/m and h n<=m,

    |grad_v log r|<=2L_R,
    |grad_v r|<=2L_R/h.                                (RAC2)

These constants are independent of the spatial Gaussian width and
of S. Positive total recent mass makes n strictly positive; if that
mass is zero all recent terms vanish.

The same kernel inherits RFV's velocity moderation:

    K_S(z-L_0 w)<=Omega_R(w) K_S(z),
    Omega_R(w)=2^((d+3)/2)(1+|w|^2/R^2)^((d+3)/2),
    L_0=(0,I)^T.                                       (RAC3)

Uniform bounded-Gaussian endpoint laws on the fixed A band imply

    sup_(incoming history,A mark) E|w|<=C_w,
    sup_(incoming history,A mark) E Omega_R(w)<=C_A(R).  (RAC4)

No actual increment cutoff is imposed to obtain these bounds.

## RAC2. The full A entropy term has both signs controlled

Fix terminal t and condition only on the complete non-A clock N_0.
Use NAC's actual normalized A-Palm incoming histories and endpoint
kernel. Put eta=exp(-(t-s)/h), gamma=exp(-lambda_A(t-s)/2). The current
and post-A weights are

    alpha_pre=2-gamma W_pre,
    alpha_after=2-gamma W_pre/2,
    beta_pre=eta Z_h(s-)+R_pre,
    beta_after=eta Z_h(s-)+R_after+eta b_s/h.              (RAC5)

All expectations below are conditional on N_0. In particular

    1<=alpha_pre<=alpha_after<=2 alpha_pre,
    mass(n)=N<=a_max,
    E Z_h(s-)<=a_max,
    0<=R_after<=a_max(1-eta).                            (RAC6)

The first two old weights are predictable with respect to the endpoint
w at this A event. The recent postweight need not be predictable.
The upper bound on R_after holds pointwise in the post-event history.

For a test phi let K_S^*phi be its pullback to the original state.
The exact fixed-terminal A operator uses POST weights:

    c_n^A(phi)=lambda_A E_A[beta_after
                         ((K_S^*phi)(z_after)-(K_S^*phi)(z_pre))],

and the analogous formula with alpha_after for c_m^A. Each operator
has zero total mass. Its logarithmic entropy production is therefore

    P_A=integral log r c_n^A-integral r c_m^A.            (RAC7)

This formula includes the current accepted birth. It has no omitted
pure weight increment: the fixed-terminal weights are progressive
Doob martingales, whose product formula is precisely the postweight
state-increment formula above.

RAC2 immediately proves the coarse two-sided bound
`|P_A|<=C_R/h`: beta_after<=1/h, alpha_after<=2, and the velocity
test differences are bounded by their Lipschitz constants times |w|.
The following stronger estimate uses the actual decomposition RAC5.

For the recent term, the pullback of log r is still 2L_R-Lipschitz
in velocity. Hence

    |integral log r c_n^A|
       <=2L_R lambda_A E_A[beta_after |w|]
       <=2L_R lambda_A [a_max C_w+eta C_b/h],            (RAC8)

where C_b bounds E_A[b_s|w|]. One may use C_b<=R_0/2 for DBP's
accepted |w|<R_0 channel, or C_b<=C_w/2 directly. The predictable
eta Z_h part is paid by RAC4 and E Z_h<=a_max; the correlated
R_after part is paid by its pointwise cap a_max(1-eta). No endpoint
independence of R_after is used.

For the old term, let m_out be the pre-state observation weighted by
alpha_after and m_in its post-state observation with the SAME weight.
Predictability of alpha_after and RAC3--4 give pointwise

    m_out<=2m,     m_in<=2 C_A(R)m.

Consequently

    |integral r c_m^A|
       <=lambda_A integral r(m_in+m_out)
       <=2lambda_A[C_A(R)+1]N.                          (RAC9)

Combining RAC8--9 proves, uniformly in the Gaussian covariance,

    |P_A(s,t)|<=C_R[1+exp(-(t-s)/h)/h].                 (RAC10)

For every terminal strip [t-epsilon,t],

    integral_(t-epsilon)^t |P_A(s,t)|ds
       <=C_R[epsilon+1-exp(-epsilon/h)].                (RAC11)

This is conditional on every admitted N_0. It pays BOTH signs,
including the opposite A sign in CBT14, for the CURRENT-velocity
rational observation. In particular a fixed physical strip has an
O(1) A budget uniformly as h decreases to zero. This is a stronger
conclusion than NAC's upper-production estimate for a Gaussian-only
observation; it relies essentially on RAC1--3.

## RAC3. The same score removes the incoming-history leverage loss

Consider one non-A bridge of size q and fraction u. Let Q_m,Q_n be
the observed matrix densities with covariance per FRACTION Q_j tau_j,
for its old and recent weighted components. This matrix is bounded
between structural multiples of q I. Let D_m,D_n be their observed
actual increment currents, and J the observed additional EWB current
of the recent terminal Doob weight. The old terminal weight is
constant throughout this bridge, so its additional current is zero.

Weighted SDK/EWB gives, after the same observation K_S,

    div_v Q_m=-D_m/u,
    div_v Q_n=-D_n/u+J.                                (RAC12)

All derivatives can be placed on K_S. RAC1 and the bounded covariance
therefore give the POINTWISE estimates

    |div_v Q_m|<=C q L_R m,
    |div_v Q_n|<=C q L_R n.                             (RAC13)

Define T=-(div_v Q_n-r div_v Q_m). Then

    (D_n-r D_m)/u=J+T,
    |T|<=C q L_R n.                                    (RAC14)

For predictable weights J=0, this includes
`|E[Y|observed phase,j]|<=C_R q u` in every incoming-history component.
It is stronger for this observation than the Gaussian-leverage
estimate: arbitrary posterior mixing of incoming histories introduces
no inverse-q or inverse-lag term.

Let the Gaussian part decrease during this fraction by
theta q(1-u)L_0 L_0^T as in WIC. The rational factor is fixed in
the current velocity direction during the bridge. WIC's exact
entropy identity and RAC14 become

    H'(u)=(1/2)integral T.grad_v log r
                       +integral J.grad_v log r
                       +(theta q/2)F_v,
    F_v=integral n |grad_v log r|^2.                     (RAC15)

The full coefficient of J is ONE: one half comes from the weighted
increment identity and one half from the explicit EWB current. The
anti-heat Fisher still has its positive sign. In particular

    |H'(u)|<=C_R(1+theta)q N+2L_R integral |J|.          (RAC16)

This pays the actual entire bridge entropy variation directly; it
does not hide an incoming-history entropy cap at each atom.

## RAC4. Sum over the actual non-A bridges

On a terminal strip put

    K=a_max(1-exp(-epsilon/h)),
    S_strip=sum_(non-A marks in strip) q.

NAC/FEB's localized EWB energy, ellipticity, and the observation
perspective imply

    sum_bridges integral_0^1 integral |J|^2/(q n)du<=C K. (RAC17)

This bound is conditional on N_0. Every observed recent population
has the same mass N, so Cauchy--Schwarz over all intervals and phase
points gives

    sum_bridges integral_0^1 integral |J|du
       <=C sqrt(K N S_strip).

Consequently

    sum_bridges integral_0^1 |H'(u)|du
       <=C_R[(1+theta)N S_strip+sqrt(K N S_strip)].      (RAC18)

The right side is finite. Thus the infinite-activity entropy variation
is absolutely summable; a finite-interval approximation has an actual
limit here, rather than merely a formal signed telescope.

Since N<=a_max and
`E S_strip=epsilon integral q nu_0(dq)<infinity`, averaging clocks
gives the uniform estimate

    E sum_bridges integral_0^1 |H'(u)|du
       <=C_R[epsilon+sqrt(epsilon K)]                  (RAC19)

for theta in a fixed bounded interval. This uses the upper q cutoff
of DBP and leaves the original physical endpoint law unchanged under
that already specified absolutely continuous reduction.

There is a sharper small-strip version. FPB at exponent TWO uses the
whole population as its reference and gives

    sum_bridges integral |J|^2/(q m)<=C K^2.

Since mass(m)=M<=2, Cauchy--Schwarz now yields total current at most
`C K sqrt(M S_strip)`. Consequently the valid bound RAC19 can be
supplemented by

    E sum_bridges integral_0^1 |H'(u)|du
       <=C_R[epsilon+K sqrt(epsilon)].                 (RAC19a)

In particular the additional future-remainder logarithmic current,
divided by the strip width, is at most C_R sqrt(epsilon)/h when
epsilon<=h. It tends to zero at fixed h uniformly in the spatial
observation width. The O(K) logarithmic energy alone would not give
this vanishing. This refinement justifies the sharper diagonal passage
used in ZTD; it does not improve the critical discounted-entropy
coefficient in that identity.

## RAC5. The added physical transport current is exact and must remain

Use CBT5's Gaussian covariance characteristic with terminal Gaussian
covariance diag(e I,0), and keep p_R in CURRENT velocity at every
physical s. Thus the R^2 terminal-Gaussian terms in CBT5 are omitted;
the fixed R in this note belongs ONLY to p_R. At the terminal endpoint
the total observation is exactly gamma_e in position times p_R in
velocity. An auxiliary terminal Gaussian velocity variance may be
sent to zero at fixed e; all estimates above are uniform in it.
Write g_m,g_n for the Gaussian-only
observations before convolving by p_R, and define

    m=p_R*_v g_m,    n=p_R*_v g_n,
    D_m=(z p_R(z))*_v g_m,
    D_n=(z p_R(z))*_v g_n.

The Gaussian covariance characteristic cancels its own transport
commutator. Convolving its range equation by p_R leaves the actual
spatial fluxes

    J_m=v m-D_m,       J_n=v n-D_n.                     (RAC20)

Thus the integrated phase entropy has the signed RANGE production

    P_R(s,t)=-integral(D_n-r D_m).grad_x log r.           (RAC21)

Equivalently, if
`C_R(z)=c_d R/(R^2+|z|^2)^((d+1)/2)` is the Cauchy density, its exact
Stein identity `z p_R=-R^2 grad C_R` gives

    P_R=R^2 integral (grad_v n_C-r grad_v m_C)
                                      .grad_x log r,
    m_C=C_R*_v g_m,    n_C=C_R*_v g_n.                  (RAC22)

The two observations p_R and C_R are distinct. Replacing n_C,m_C by
n,m would turn this into DLG's Gaussian mixed current incorrectly.
The base marginal itself is unchanged by the centered p_R factor.

At positive spatial smoothing and entropy regularization, the actual
fixed-terminal chronology on [a,t] is

    H(t)-H(a)
       =sum_(non-A bridges) [H(1)-H(0)]
                       +integral_a^t [P_R(s,t)+P_A(s,t)]ds. (RAC23)

Masses are constant in s, so canonical and raw entropy differences
agree. There is no discounted death/source term in this fixed-terminal
family. The physical A term is exactly RAC7, and the covariance is
constant across each such event. RAC18 provides the infinite-bridge
passage; RAC11 pays the A range term. Standard fixed-positive-width
moment exhaustion supplies the range identity. No separate P_X term
is required when the FULL phase entropy is used.

The cap gives 0<=H^can<=N log(M/(hN)); its averaged terminal value
is O(1+log(1/h)). Drop the nonnegative initial canonical entropy.
RAC11, RAC19, and RAC23 yield the actual signed strip bound

    E integral_(t-epsilon)^t P_R(s,t)ds
       <=C_R[1+log(1/h)+epsilon+sqrt(epsilon K)
                                      +1-exp(-epsilon/h)]. (RAC24)

All constants are independent of the spatial Gaussian width. This
bound may also be integrated over terminal t on a compact interior
time interval. The estimate is for the actual two-time Doob family
and the actual future non-A Gaussian covariance, not a frozen prior.

## RAC6. The remaining concrete diagonal gate

At fixed positive spatial width e, sending epsilon to zero in the
strip average recovers the physical diagonal formed from the actual
discounted cohort CONDITIONAL ON THE SAME complete non-A clock N_0,
under the fixed-parameter regularized passages. Averaging this
nonlinear conditional current is not automatically the current of
the unconditioned physical mixture used by DLG. In addition, RAC24
divided by epsilon contains the entropy edge
`C_R[1+log(1/h)]/epsilon`. Its uniformity in e does not permit taking
epsilon to zero at no cost.

RDG6 in `clock_rational_discounted_log_gate.md` now supplies a matching
physical gate by keeping N_0 as a visible static label throughout.
Its extended physical entropy dominates the unconditional one, and
it proves divergence of h times the averaged CONDITIONAL physical
current. Thus no nonlinear clock-mixture identity is needed.

A sufficient next estimate would compare that SAME labeled physical
diagonal with one FIXED conditional strip uniformly in e, for example

    liminf_(e->0) P_ext^R(h,e)
       <=(C/epsilon) liminf_(e->0)
             E integral_t integral_(t-epsilon)^t P_R(h,e;s,t)ds dt
                                                     +C/h,       (RAC25)

On BOTH sides the nonlinear current is formed conditional on the same
complete non-A clock before averaging. Convexity of relative entropy
alone does not identify it with the current of the unconditioned
mixture, and the extended RDG gate does not require such an identity.
With C independent of h at a fixed epsilon>0, RAC24 would then make
the right side O(log(1/h)/epsilon+1/h), the scale required by an
appropriate rational-observation counterpart of DLG. No claim that
RAC25 holds is made. A formulation in which a coefficient less than
one multiplies the physical discounted entropy would also suffice.

TSC's weak diagonal source conversion alone has derivative constants
for the entropy tests as e decreases. Integrating terminal t also
changes the future Gaussian covariance, including its clock heat
jumps, and introduces the exact incoming terminal source and death
from TSC6/19. Those terms must be retained before seeking a uniform
version of RAC25. The old critical incoming-history leverage and the
opposite finite A sign are now paid for this modified observation;
the unresolved issue is this specific terminal-rectangle/diagonal
conversion. The matching physical rational-current gate on the labeled
space is now supplied by RDG6; the separate nonlinear clock-mixture
conversion has been avoided, not presumed true.
