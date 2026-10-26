# Localized full-clock entropy for a continued phase and a reset color

Date: 2026-10-26. Author: `/root/alternative_analysis`.
Status: complete auxiliary candidate; author checked, separate review
requested. This integrates NCL's actual exit-color construction into UCF's
direct full-clock unconditional balance. It pays the local color source and
exit seams by the original stopped deficit. The remaining signed passive
current on evolving priors is not estimated and the target is unresolved.

Complete inputs read: `near_extremal_exit_color_localization_20261026b.md`
(NCL), frozen `7e42801245a34540bcb5cb80d109c6537602c90c`;
`full_clock_unconditional_entropy_balance_20261026b.md` (UCF);
`full_directional_clock_entropy_balance_20261026b.md` (DFB), including its
L1-BV repair; DAC, DCF, SCM and the original SCI stopped interface used by
NCL. The NCL source/energy estimates are reconstructed where needed below.
This final NCL version distinguishes geometric exit rho from rho wedge T,
includes every nonjump exit, and freezes the PRE-JUMP alive/dead branch
in its smooth current reference. All three conventions are used here.

## LUC1. Hidden state and the actual continued original law

Use NCL's strict comparison core, initial branch label I in {0,1}, original
geometric exit rho, and integration horizon tau=rho wedge T. Before rho
use the EXISTING original SCI approximating phase law. Continue phase after
rho with a fresh admissible additive stable process and continue Y'=V.
The dead flag never becomes alive again. This is a concrete concatenation
at a stopping time, not a solution of a new rough SDE.

The latent prestate is H=(I,A,Z), A=1_(r<rho), Z=(Y,V). The actual
predictable velocity kernel may depend on this hidden flag, but stays
increment-even and within the same stable bounds. DAC's predictable
directional marking therefore still supplies an exact full clock with
intensity dr m(dtheta)nu(dq). The Gaussian observer sees ONLY the phase Z
plus independent noise. It sees neither I nor the alive/dead flag nor the
actual clock. Full phase mass is retained after exit; no cemetery phase
or label-revealing observation is introduced.

Use the same physical time t_star-r for both initial-label populations.
On the alive path put F_r=f(t_star-r,-Y_r,V_r) and assume the original
SCI stopped interface dF=dM+d_r dr, |d_r|<=e, retaining every original
triggering jump and its actual overshoot value. For

    delta=E|I-F_0|+Te,

NCL gives

    E|I-F_tau|<=delta,
    E int_0^tau Gamma_K(f)dr<=3delta.                   (LUC1.1)

Its individual classical cutoff consistency error is included in e; no
uniform derivative bound over solutions and no rough-law limit is assumed.

Set b_r=F_r while alive and b_r=I after actual geometric exit, for 0<=r<=T.
Capping the integration at T does NOT itself reset or mark a path dead.
Physical-time BV integrals use the Stieltjes interval (0,T]: b_0 is the
given initial color and b_T is the post-reset value if an actual geometric
nonjump exit has an atom at T. The same endpoint convention is used in
the entropy boundary formula. All current flags mean their predictable
pre-jump values; the terminal flag is updated only at the actual endpoint.
At a phase jump from an alive prestate the TRUE endpoint color is f_post
if the actual endpoint stays in the core and I if that endpoint exits.
On an auxiliary Brownian interpolation the exit decision is made only
at the ACTUAL terminal endpoint. An intermediate interpolation excursion
does not change the flag or the original physical process.

Let Gamma_b be the full kernel energy of these actual terminal colors.
After exit it is zero. Original exit compensation and (LUC1.1) imply

    E int_0^T Gamma_b dr<=8 delta.                       (LUC1.2)

Indeed on exit jumps |I-f_pre|^2 is at most
2|f_post-f_pre|^2+2|I-f_post|^2, and the integral of the latter exit
deficits is their single retained exit expectation, at most delta.
This is the exact energy used by all subsequent current estimates.

## LUC2. Smooth branches plus an integrable endpoint correction

Choose NCL's fixed smooth cutoff chi, equal to one on a neighborhood of
the core and compactly supported in a larger strict classical region. Put

    F^I(r,z)=I+chi(r,z)[f(t_star-r,-y,v)-I].

Each branch has finite individual derivatives needed for the Gaussian
argument. On the alive core it equals f and has the same transport
derivative. For a DEAD prestate use the globally constant branch I.
These are smooth test extensions; the actual color is still b, and the
actual phase law is not changed.

For a frozen current theta,q and hidden prior P, let p,q_col be its
Gaussian state/colored densities. Let q_col,1^sm be the endpoint colored
density obtained by retaining the current smooth branch through this one
jump, while q_col,1 is the TRUE endpoint colored density. Their difference
is supported only on an alive jump exit, and

    ||q_col,1-q_col,1^sm||_1
       <=r_(theta,q)(P)
       :=E_P,E_G[1_(alive,exit)|I-F^I(r,Z_post)|].       (LUC2.1)

For pre-alive states this difference is chi_post(I-f_post); for dead
states it is zero. Since 0<=chi<=1, original exit compensation gives

    int_0^T dr int_S m(dtheta)int nu(dq)r_(theta,q)(P_r)
       =E[1_(rho<=T,jump exit)|I-F^I(rho,Z_rho)|]
       <=delta.                                        (LUC2.2)

This is a bound on the SAME original pre-exit law, now viewed as part of
the continued hidden-state law. There is no conditioning on a future
favorable event or a comparison to a receiver law.

For a positive Gaussian covariance Sigma, put ell=xi^T Sigma^(-1)xi,
where xi is the current direction in comoving coordinates. DFB3's symmetric
Taylor argument on each smooth branch gives

    ||delta p||_1<=min(2,C q ell),
    ||q_col,1^sm-q_col||_1
                  <=min(2,C_f q[1+sqrt(ell)+ell]).       (LUC2.3)

The constants C_f are individual finite classical constants. They are used
only to justify the identity. They do not enter the paid-error estimate
in LUC7. Integrating the small/large q bounds is legitimate under the full
stable clock. Equation (LUC2.2) supplies the additional finite L1 variation
of the true endpoint correction even though the reset color is not smooth
as a function of physical velocity or of the hidden flag.

## LUC3. The nonjump reset is a separate finite-variation measure

When rho is not a phase-jump exit, reset b from F_rho to I at the same
continuous phase point. This includes spatial exits, continuous velocity
boundary hitting by an infinite-activity path, and any admitted geometric
time-boundary exit. Define the expected signed color measure

    M_nonjump(dr,dz)
      =E[1_(rho<=T,Delta Z_rho=0)(I-F_rho)
                                         delta_(rho,Z_rho)(dr,dz)].

Its total variation is <=E[1_(rho<=T)|I-F_rho|]<=delta. One can retain
the hidden branch in this measure before projecting to phase; the same
bound holds. It need not have a density in physical time. Its color jump
is not a Levy jump of the phase and is not included in Gamma_b or J_b.

At such a reset the phase distribution is unchanged. For any two coupled
colors in [0,1] on the SAME phase law, the Gaussian entropy satisfies

    |R(b)-R(c)|<=2E|b-c|.                               (LUC3.1)

This follows from |m_b^2-m_c^2|<=2|m_b-m_c| and conditional Jensen.
For a time-continuous part of the color measure its first variation has
the same bound. At an atom use the exact finite difference (LUC3.1), not
only its linearization. Thus the BV entropy measure generated by all
nonjump resets has total variation at most 2delta at each fixed positive
covariance, and at most

    2W(H-h_0)delta<=2WH delta                            (LUC3.2)

after integrating h in [h_0,H] and da/a over [a_0,a_1].

Jump exits are ALREADY included in the true terminal b_post of LUC1 and
the correction (LUC2.1). They must not be added again to M_nonjump or as
another entropy seam. This accounting distinction is essential.

## LUC4. Gaussian L1-BV chain rule for the hidden reset color

Let P_r be the unconditional latent law of (I,A,Z); write R(P_r,b_r;D)
for the posterior quadratic entropy when the observation is Z+G_(2D).
Use the independent full copied covariance C_h and amplitude interval
of UCF. Since the phase continues after exit, its Gaussian density remains
a positive probability density, and 0<=q_col<=p throughout.

After the exact comoving change in DFB2/UCF2, the phase density is L1
absolutely continuous under its full predictable kernel. The smooth-branch
color has an L1 time derivative from its bounded individual transport
derivative and full generator. The additional true jump-endpoint correction
has finite integrated L1 norm by (LUC2.2). Finally M_nonjump contributes
an L1-valued BV color measure after Gaussian convolution, of variation
at most delta. These statements follow by applying the original stopped
product Ito formula to each smooth branch, continuing phase after rho,
and retaining its actual jump and nonjump reset terms; the branch indicator
alone does not create a phase source.

Hence the TRUE smoothed colored density is L1 BV in physical time.
This does not declare the reset label globally classical. The cone
estimate

    |q_1^2/p_1-q_0^2/p_0|<=|p_1-p_0|+2|q_1-q_0|

justifies the perspective chain rule including its exact atomic color
increments and continuous BV part. The AC physical jump generator uses
the infinitesimal mixture first variation. Its exact nonnegative defect
is UCF2.3/GPJ, for the TRUE endpoint b_post. The defect is integrable on
positive-h rectangles by the original Gamma_b bound and C/h copied
precision estimate. The source and BV terms are integrable by the bounds
above. Thus no hypothetical phase density, phase moment, or globally smooth
reset function is being used.

The free-flow identity still holds for the latent law because only the
observed phase is linearly transformed; I and the flag are transported as
unchanged hidden labels. The covariance transform D_h=F_h C_h F_h^T is
pure jump, and the directions match along r+h constant. Its monotonicity
D_h>=D_(h_0) gives the same single inverse-moment dominator as DFB3.
The partition proof of the diagonal identity extends to the BV reset
measure: integrate continuity of copied Gaussian tests against its finite
time variation. The copied process is almost surely continuous at each
fixed physical-time-derived h; Fubini against that finite deterministic
expected variation measure permits this passage even when the reset-time
measure has atoms or is singular. At its atoms retain (LUC3.1) exactly.

## LUC5. Actual source cancellation and the complete local balance

At an alive hidden prestate define the signed original exit flux

    R_exit(r,H)=int_(jump exits core)(I-f_post)K(r,H,w)dw,

and put it zero on dead states. For I=0 or I=1 its integrand has a fixed
sign, and compensation gives

    E int_0^T |R_exit(r,H_r)|dr<=delta.                 (LUC5.1)

The actual full clock mean seam obeys, at an alive prestate,

    int_S m(dtheta)int nu(dq)J_b(theta,q)
                                      =L_K f+R_exit.

The continuous color derivative along free transport is d_r-L_K f;
on dead states it is zero. Consequently the common-covariance seam and
this derivative cancel to the hidden source

    eta_r(H)=A d_r+R_exit(r,H),
    E int_0^T |eta_r(H_r)|dr<=Te+delta<=2delta.           (LUC5.2)

This is the actual jump-reset convention. The R_exit term must NOT also
be charged as a separate jump entropy seam. The chi decomposition in
LUC2 merely proves its L1 integrability and does not change this algebra.

Set Ubar(r,h)=E_copy int da/a R(P_r,b_r;a C_h). On h>0 the rigorous
distributional balance from LUC4 is

    (partial_r-partial_h)Ubar
       =Ibar_b+Ebar_disc,b+Qbar_disc,b-Bbar_true,b
                                    +Sbar_eta+E_nonjump. (LUC5.3)

Here every clock term is EXACTLY its UCF full-clock definition at the
SAME continued latent prior and true endpoint color, and

    Sbar_eta=2E_copy int da/a <K_(a C_h)b,eta_r>_(P_r).

E_nonjump is the signed BV entropy measure described in LUC3; its
variation on the rectangle is bounded by (LUC3.2). The source satisfies
int|Sbar_eta|drdh<=4WH delta. There is no actual exit mass deletion,
revealed cemetery label, copied-clock omitted charge, or unrecorded
triggering jump. The actual whole phase may have a non-Markov marginal
because of the hidden flag; its predictable conditional kernel is the
one used throughout and satisfies the hypotheses of the clock construction.

## LUC6. The copied h=0 edge and the actual rectangle boundaries

The four positive-h rectangle edges remain

    int_(h_0)^H[Ubar(T,h)-Ubar(0,h)]dh
       -int_0^T[Ubar(r,H)-Ubar(r,h_0)]dr.               (LUC6.1)

The upper/side edges are not discarded. For the lower copied edge, NCL6
gives, with R_0(r)=E[(E[b_r|Z_r])^2],

    lim_(h down to0)E_copy R(P_r,b_r;a C_h)=R_0(r),
    R_0(r)>=E I-2delta-P(rho<=r).                      (LUC6.2)

The label may be nondeterministic at a phase after exit; this is why the
conditional variance term is retained. To check its bound, choose a common
deterministic [0,1]-valued extension g_r(z) equal to f on the alive core.
Then E Var(b_r|Z_r)<=E|b_r-g_r(Z_r)|^2<=P(rho<=r). Approximation of the
conditional mean by bounded continuous tests proves the vanishing-Gaussian
limit, without any prior moment. The bounded limit can be integrated in r
and the fixed log-amplitude interval.

For starts in a fixed smaller compact and a short structural time, the
original stable maximal estimate gives P(rho<=T)<=C T. This is separate
from delta and presumes no additional arbitrary early source stop. Any
such stop's probability must be added explicitly. In particular the fixed
terminal integration horizon T is not counted as a geometric exit.

## LUC7. Complete paid reduction and exact remaining obligation

Let E_b=E int_0^T Gamma_b dr<=C delta. All of UCF's true-color estimates
apply to this latent prior and actual terminal b, because they require
bounded colors, the same current state and original energy, not a smooth
deterministic phase color. They give:

* Hessian and FULL diffusion color freezing: C sqrt(H T E_b).
* Absolute martingale-color current payment, spending no diffusion:
  C sqrt(H T E_b).
* FULL coefficient-one mixture-defect freezing:
  C sqrt(H T E_b)+C H E_b.
* Disclosure mismatch C sqrt(H T E_b), quadratic disclosure C H E_b.

Together with (LUC3.2) and (LUC5.2), the total paid error, as a signed
measure on [0,T] times [h_0,H], has variation at most

    C sqrt(H T delta)+C H delta,                       (LUC7.1)

uniformly in h_0>0. All actual current sizes are included. The remaining
interior expression is exactly the full-clock passive residual

    E_copy int da/a int_S m(dtheta)int nu(dq)
                       [I_(theta,q)^0-B_(theta,q)^0]
      =E_copy int da/a int_S m(dtheta)int nu(dq)
             [T_(theta,q)^0+fixed-prior Gaussian insertion loss],

where the attached label is b_pre on the SAME current latent law. Its
entire negative diffusion and favorable mixture defect remain. No sign
or structural upper bound for this signed first variation on the actual
evolving priors is established here.

Thus the actual local-exit/color-source obligation is closed for the
stated near-extremal continued-phase construction, with its explicit lower
entropy-edge loss P(rho<=r). This is an auxiliary reduction, not a proof
that the retained passive current is controlled, nor a spatial information
bridge, nor the target Holder estimate. The individual SCI consistency
limit remains in delta in the original order of the classical interface;
no uniform solution derivative estimate or rough martingale-law limit is
introduced by this construction.
