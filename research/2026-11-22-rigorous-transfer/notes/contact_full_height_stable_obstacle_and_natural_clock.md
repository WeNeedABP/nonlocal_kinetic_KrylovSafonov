# Full-height stable obstacles pay actual exit heights and natural clock

Date: 22 November 2026. Author: `/root/contact_envelope`.
Identifier: **HSC35-contact**.
Status: **proved finite-observation construction with explicit native
source/receiving premises; independent audit requested**.

This builds the stopping obstacle directly on a NONNEGATIVE ORIGINAL
HEIGHT F. It retains its actual unbounded receiving values. A fixed
positive running cost pays the natural stable auxiliary clock, while
the original height source pays the full terminal height, both signs of
physical receiving curvature, and absolute material action. No conversion
from a bounded exponential deficit to a far exit height is used.

The exact stable-floor implementation follows SOCF35,
`challenge_full_tail_observed_stable_obstacle_law.md`, frozen
`e7b898b24d89cfd18d1a4d32cb9105aa1b2af71a`, whose independent audit was
requested when this note was written. The frozen finite stopping proof
is reconstructed below, including the unbounded terminal-reward limit.
The source-floor split is the height-sign counterpart of SOCN35. SRT35
and CTS35 are used only at their separately audited scopes.

This is not a resolution of the kinetic target. In particular, the
scalar spatial meeting consequence does not identify the two velocities
or provide a source trace at its possibly singular meeting time.

## 1. Original height and explicit finite-stage premises

Fix `0<sigma<2`, `0<lambda<=Lambda`, a physical horizon T, and a compact
physical source box. Assume the complete original height satisfies

    F>=0 on all velocity receivers,
    (Y+L_k)F<=C_src,
    lambda<=k(w)=k(-w)<=Lambda,                       (H1)

at the legal original sources. Here `C_src>=0` is fixed at the stage.
The original row may be merely measurable. We use forward
`Y=partial_t+v.grad_x` for notation; the declared reverse convention is
handled by the usual velocity reflection in the actual elapsed-time
law, without altering the row bounds.

The following are the precise receiving premises for this construction.

- F is finite and Borel on the full receiving space and classical on
  the finite source/receiving regions where its jets or moduli are used.
- At the fixed stage, uniformly over the relevant frozen `(t,x)`,
  `F(t,x,v)<=C_stage(1+|v|^b)` for some `0<b<sigma`.
  A more general uniform subcritical tail-integrability and one-step
  moment premise could replace this bound, but is not used here.
- For the finitely many constant auxiliary rows chosen below,
  `L_(a_I)F` is bounded on the buffered live velocity region and has the
  stated fixed-stage modulus on its compact subsets. The analogous
  finite-source modulus for the residual extremal test is available
  after the explicit mark approximation. These are receiving/operator
  continuity premises, not regularity of k.

The operator modulus follows, for example, from classical continuity on
each required finite receiver box, a uniform local C2 velocity bound,
and the displayed subcritical tail growth. The far tail is then made
small before using the finite receiving modulus. If only Borel exterior
data are available without that uniform tail/modulus interface, retain
the operator-modulus premise explicitly; do not infer it from source
smoothness alone.

The native fields F=h+P are intended inputs because their original
source upper bound and nonnegativity are the quantities needed here.
For a concrete native use, these three finite-stage premises and the
source-valid boxes must still be checked for the chosen complete fields.
No new field or exterior-value substitution is made by this theorem.

## 2. Full stable auxiliary rows and residual approximation

Fix

    0<c<lambda,
    0<eta_0<lambda-c,
    M=Lambda-c,
    eta_1=lambda-c-eta_0>0.                          (H2)

Choose finitely many disjoint symmetric mark cells A_j in a finite
annulus. For each subset I use the actual row

    a_I(w)=eta_0+(M-eta_0) sum_(j in I)1_(A_j)(w).    (H3)

Its velocity law is an exact eta_0-stable process plus a finite
compound Poisson excess process. Every mark retains a positive stable
floor; the outer tail is not discarded. Define full paired curvature

    P_F=(1/2)int (delta_w^2 F)_+ nu(dw),
    N_F=(1/2)int (delta_w^2 F)_- nu(dw).

The residual lower extremal operator is

    M^-_(eta_0,M) F=eta_0 P_F-M N_F.

The finite cells can be chosen so that on the declared compact source
region

    0<=min_I L_(a_I)F-M^-_(eta_0,M)F<=epsilon_J.     (H4)

Indeed only the NEGATIVE excess above the exact eta_0 base is being
approximated. Its omitted small marks use the actual local C2 bound.
At a live source with `F<=H`, nonnegativity at ALL receivers gives

    (delta_w^2 F)_-<=2F<=2H.

Therefore the omitted far negative excess costs at most
`C H R_mark^(-sigma)`, even though F itself is unbounded at far
receivers. On the remaining finite annulus, fine symmetric cells and
continuity approximate the integral of the negative part by the
negative parts of its cell averages. The exact base operator continues
to see the full unbounded positive receiving tail.

## 3. Frozen height obstacle with actual unbounded boundary reward

Freeze `(t,x)`. Let D be a bounded open live velocity set on which
`F<H`, with H finite. A receiver outside D is terminal and receives its
ACTUAL height F. For each constant row H3 let `tau_D^I` be its first D
exit, observed continuously. With an observation length h>0 write

    theta_I=h wedge tau_D^I,
    T_I f(v)=E_v[f(V^I_(theta_I))]+q E_v[theta_I],    (H5)

where q>0 is a fixed running cost and `0<=f<=F`, with `f=F` outside D.
The one-step reward is finite: the stopped duration is at most h, and
the full constant row has every moment of order strictly below sigma.
The growth premise in Section 1 therefore controls the actual exit
overshoot. These are canonical Borel killed Lévy kernels, as in SOCF.

Set S_0=F and iterate

    S_(n+1)=F outside D,
    S_(n+1)=min{F,min_I T_I S_n} inside D.             (H6)

Then `0<=S_(n+1)<=S_n<=F`. Dominated convergence for each one-step
kernel, dominated by its integrable F receiver, gives a nonnegative
Borel limit satisfying

    S=F outside D,
    S=min{F,min_I T_I S} inside D.                   (H7)

On the continuation set `S<F`, choose the first minimizing row from a
fixed finite enumeration. Run it to the next observation or true D
exit. At a surviving observation stop if `S=F`; otherwise repeat.
The selector is Borel because the list is finite.

At every continuation observation,

    E[S(next)-S(previous) | history]
                              =-q E[interval duration | history]. (H8)

Nonnegativity of S gives on truncated histories

    q E elapsed_aux<=S(sender),
    E N<=1+S(sender)/(qh),                          (H9)

because all but a final forced-exit interval last exactly h. Hence the
interval count N is finite almost surely and the expected auxiliary
duration is finite.

### The unbounded terminal-height limit

At an observation truncation n, split the stopped S value as

    S_stopped=F_terminal 1_(N<=n)+S(V_n) 1_(N>n).

The first expectation increases to `E F_terminal` by monotone
convergence. The second is at most `H P(N>n)` and tends to zero:
every surviving source is inside D and has `S<=F<H`. Thus the terminal
height is integrable and passage in H8 yields the EXACT identity

    F(sender)-E F(receiver)=W+q E tau_aux,
    W=F-S>=0.                                      (H10)

No uniform-integrability guess for the unbounded exit reward is needed.
The first-height identity itself supplies its integrability through
this terminal/surviving decomposition. A contact sender selects the
identity. All forced exit receivers and their full heights are kept.

The value is attained: H7 makes `S+q elapsed_aux` a submartingale under
any competing policy with the same observation and forced-exit rules,
and H8--10 attain equality. An infinite-mean
clock has infinite cost unless its payoff is already excluded; F is
nonnegative, so it cannot improve the finite value. This is an actual
full-tail finite-observation construction, not an unconstructed rough
infinite-activity state-feedback SDE.

## 4. Buffered contacts and the original height source

At an `S=F` contact, H7 and `F>=S` imply for every I

    E_v[F(V^I_(theta_I))-F(v)]
                           >=-q E_v[theta_I]>=-qh.   (H11)

On contacts a fixed positive distance from the complement of D, stopped
Dynkin for the ORIGINAL smooth F and its finite-row operator modulus
give

    L_(a_I)F(v)>=-q-epsilon_h.                      (H12)

The error is the same explicit fixed-stage quantity as in SOCF:
first choose a displacement radius delta below the domain buffer,
then h small, obtaining

    epsilon_h<=omega_L(delta)+C_L C M h delta^(-sigma).

The bound C_L is for the full original constant-row operators on D.
The small-displacement event has no forced exit; on its complement,
the bounded operator controls both the integrand and the lost duration.
No derivative of the obstacle is used.

Combining H4 and H12 gives

    M N_F-eta_0 P_F<=q+epsilon_J+epsilon_h.           (H13)

Use an inner physical guard `|x|,|v|<R, F<H/2` and the frozen outer
auxiliary domain `|v|<2R, F<H`. After a completed obstacle contact,
stop the whole law if the inner guard fails. The fixed height gap and
the two velocity radii provide the contact buffer at the classical
stage. Physical motion between deterministic mesh times is the exact
c-stable kinetic reference, with the actual source/time/height exit
receiver retained. Positive-age physical densities legalize an
original source inequality holding only almost everywhere.

The fixed-stage modulus/maximal-displacement argument gives an expected
physical error epsilon such that

    E int_physical [M N_F-eta_0 P_F-q]_+ dr<=epsilon. (H14)

This epsilon includes the finite-mark, observation-length, and physical
mesh errors in their declared order. It can be made arbitrarily small
after the fixed height/source/receiving data are chosen.

From H1,

    A_c F:=(Y+L_c)F
       <=C_src-(lambda-c)P_F+M N_F
       <=C_src+q-eta_1 P_F+error.                   (H15)

Every receiving integral in this source inequality is the full original
height integral. The original source is never used on paused auxiliary
motion or after a true exit.

## 5. Full-height, clock, and physical action ledger

Let `H_0=E F(initial)` and include an initial obstacle excursion if
needed. Let U_aux be the sum of every performed auxiliary duration,
including one ending at a true source or height exit. Put

    K=H_0+(C_src+q)T+epsilon.

Stopped Dynkin on physical pieces and the exact height drop H10 give

    E F(true terminal)
      +eta_1 E int_physical P_F dr
      +E sum_resets W+q E U_aux<=K.                 (H16)

There are only finitely many physical reset times. For fixed stage and
live height H, H9 bounds each excursion's expectation before this
telescope is used, so there is no circular integrability argument.

The opposite curvature sign follows from H14:

    E int_physical N_F dr
       <=[qT+(eta_0/eta_1)K+epsilon]/M.              (H17)

Thus both full original receiving curvature signs are paid at the
UNSCALED height level. Also

    E int_physical |A_c F| dr
                              <=H_0+2(C_src+q)T+2epsilon. (H18)

To see H18, the positive part is bounded by `C_src+q+error`, while the
signed physical integral is at least `-H_0`: the terminal height and
all auxiliary height drops are nonnegative. Subtracting the paid
`L_c F` then controls `|YF|`. The inequalities
`|L_k F|<=Lambda(P_F+N_F)` and H16--17 control the absolute original
row action as well. These are physical-source estimates only.

The operational duration satisfies

    E U_op=E(t_terminal+U_aux)
       <=2T+[H_0+C_src T+epsilon]/q.                (H19)

Every actual operational interval has a full stable row between
`min(c,eta_0)` and `max(c,M)`. Physical time advances only on physical
pieces; position evolves as `dX=V dt` and never jumps at an auxiliary
excursion. SRT and CTS therefore apply to this literal law. Nontrivial
auxiliary receiver variance is infinite, consistently with SRT; no
quadratic reset-stress resource is being inferred.

## 6. Bounded exponential energy recovered from the height obstacle

Fix any `a>0`, and define the original bounded feature and the frozen
auxiliary feature by

    G=exp(-a F),       H_S=exp(-a S).

On the full receiving space,

    0<=H_S-G<=aH                                      (H20)

for the forced-height domain: inside D use `0<=S<=F<H`; outside D they
are equal. This is a true receiver comparison, including an unbounded
terminal F.

For nonnegative heights r,r', the exponential Bregman remainder is

    B_a(r',r)=exp(-a r')-exp(-a r)
                                  +a exp(-a r)(r'-r)>=0.

It satisfies

    B_a(r',r)>=[sqrt(exp(-a r'))-sqrt(exp(-a r))]^2
                                  >=(1/4)|exp(-a r')-exp(-a r)|^2. (H21)

The first inequality reduces to `u-1-log u>=0` after taking a square
root ratio; the second uses that both exponentials are at most one.

At a continued auxiliary observation, H8 yields

    E[H_S(next)-H_S(previous)]
      =a q H_S(previous) E duration+E B_a(S(next),S(previous)). (H22)

At terminal contact/exit `H_S=G`, and the initial difference `H_S-G`
is nonnegative. Hence every auxiliary contribution is favorable for
the original bounded feature. On physical pieces the exact full chain
and H15 give

    A_c G>=B_c^F+a eta_1 G P_F-a(C_src+q+error),    (H23)
    B_c^F=int B_a(F(receiver),F(source)) c nu(dw).

All unbounded receiving heights remain in this finite nonnegative
remainder; the subcritical tail premise makes it legitimate. Telescope
H22--23, using `1-G(initial)<=a F(initial)`. One obtains

    E[1-G(terminal)] +E int_physical B_c^F dr
      +E sum_aux_intervals B_a(S(next),S(previous))
      +E sum_resets [H_S(sender)-G(sender)]
      +a q E sum_aux_intervals H_S(previous) duration
      +a eta_1 E int_physical G P_F dr
                                                    <=aK.       (H24)

Therefore physical `Gamma_c(G)`, and hence the original-row
`Gamma_k(G)`, are O(aK). The original exponential birth is paid as well,
since its nonnegative mark integrand is dominated by `Lambda/c` times
the c-row remainder. All sampled auxiliary H_S increments have total
expected squared size O(aK) by H21. This is sampled auxiliary feature
energy, not an unproved continuous-time auxiliary original-G energy.

For a native exponent `a=alpha/2`, these bounded-feature resources
tend to zero while the full-height ledger H16 remains O(1). The annular
transfer and calendar-time purity mechanism of SAE35 can be used only
after its literal finite-observation/continuum-energy requirements are
supplied; H24 does not silently identify sampled energy with every
within-interval jump.

## 7. Honest whole-path height cap and completed scalar meeting

Every live auxiliary path has `F<H`, by continuous observation of its
forced domain. Every live physical path satisfies the stronger inner
guard. Any terminal height-guard failure has actual `F>=H/2`, so H16
gives

    P(height-related premature stop)<=2K/H.          (H25)

This also pays arbitrarily large actual exit heights through their
expectation, not merely a bounded exponential deficit.

The full stable maximal estimate and H19 give a structural large-box
exit bound `C R^(-p_0)` for any fixed `0<p_0<sigma`, using
`sup |X-x_0|<=T sup |V|`. There is no hidden operational or observation
count cap. The only prematurely killed paths are the declared height
and source exits, whose actual receivers have already been retained.

For a uniform native family, assume `H_0<=C_H` and a finite source
constant `C_src=C_R` at each fixed R, with the required full receiving
premises. The parameter order for a scalar meeting is then concrete:

1. Fix the operational clock bound `C_*=3T+2` and its CTS half-space
   probability p_*, using only the row and initial bounds.
2. Choose R large enough that the full stable large-box exit bound,
   computed with C_*, is below `p_*/4`.
3. Choose the fixed running cost `q>=1+C_H+C_R`, and then H large
   enough that `2[C_H+(C_R+q)T+1]/H<p_*/4`.
4. At these fixed parameters choose the legal native/classical stage,
   mark cells, auxiliary observation length and physical mesh, making
   epsilon small enough for H19 to validate C_* and for H25 to retain
   the displayed margins.

The row bounds do not depend on q, so this order is not circular even
if C_R grows with R. Each cohort completes the physical horizon and
reaches either terminal half-space with the CTS positive lower bound.
For two scalar cohorts starting in strict spatial order, independence
then gives a completed same-physical-time spatial path meeting with a
fixed positive probability. Their original unscaled heights remain
below the fixed H along the live operational paths, and full terminal
height is still paid on the discarded exits.

The source/receiving hypotheses must be verified for the actual native
fields before applying this consequence. Even when they hold, a spatial
meeting at different velocities is not a phase meeting or a common
ordinary-time occupation component. The original target remains open.
