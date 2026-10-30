# Conditioning the non-birth clock: localized entropy and finite A-jump control

Date: 2026-10-30. Author: `/root/operational_clock_rectangle`.
Status: complete auxiliary transfer and finite-jump estimate; independent
audit requested. The centered incoming-history rectangle and terminal
spatial edge remain open.

Inputs: DBP's independent A/B flag channels, SLC's causal clock law,
SDK/UMR/EWB, TSC's two-time family, and root FEB's positive-supermartingale
entropy bracket (`root_future_birth_entropy_bracket.md`). This note
conditions only on the NON-A clock. A events are retained as finite
physical jumps, rather than being silently deleted or filled in that
conditioned clock.

## NAC1. The partial-clock conditioning and the surviving A intensity

Use DBP's fixed upper q cutoff. The A clock has intensity

    nu_A(dq)=pi_A 1_(I_A)(q)nu(dq),       lambda_A=nu_A(all),

and its complement has intensity

    nu_0(dq)=1_(q<=q_max)nu(dq)-nu_A(dq).                 (NAC1)

The two projections are independent Poisson random measures relative
to the original enlarged progressive physical filtration. This is the
joint marked-Poisson conclusion of SLC plus independent flags, not just
an equality of expected rates. The complement may retain B/C flag
labels, so the terminal B probes remain identifiable.

Condition on the COMPLETE non-A clock N_0 through the fixed horizon,
but not on the future A clock. For every physical time s, future A
increments remain independent of the enlarged history

    H_s=F_s join sigma(N_0 on the full horizon),

and have their original Poisson law. To verify this directly, joint
future clock increments are independent of F_s, and their A/non-A
channels are independent of each other. Factor the Poisson Laplace
functional against a bounded function of F_s and future N_0; the past
N_0 is already in F_s. A monotone class proves the assertion and its
stopping-time version. Thus the A compensator in H_s is still
`dt nu_A(dq)`.

The actual conditional endpoint kernel at a current atom is also
unchanged. SLC's full-clock Palm identity gives that kernel even after
conditioning on both clocks; integrate out the unrevealed future A
clock. Independent flags do not alter the original endpoint law. This
applies both to a known non-A atom and to an actual A atom in its Palm
compensator. No state/endpoint regularity is needed for this tower step.

In particular the accepted A birth-weight rate satisfies, in this
enlarged filtration,

    0<=a_s<=a_max=lambda_A/2.                             (NAC2)

The upper bound is deterministic for EVERY admitted non-A clock. This
is the essential distinction from revealing the full clock in TSC7.

## NAC2. The reduced operational dynamics retain finite range jumps

Let S_0 be the sum of non-A q marks and tau_0 its continuous inverse.
It is strictly increasing in physical time and has zero drift, since
removing one finite band-channel leaves infinite small-mark activity.
Conditioned on N_0, both are deterministic. Fill only non-A jumps with
their actual Stein bridges.

The resulting operational velocity M has a uniformly elliptic continuous
martingale part on the open non-A intervals. It ALSO has the original
A jumps at operational points `u=S_0(r)`, where r is an A time. These
points lie on the closed clock range almost surely. The operational A
compensator is

    d tau_0(u) nu_A(dq) P_(tau_0(u),q)(dw).               (NAC3)

This follows by the same Stieltjes change of variables as OBC, now
applied to predictable A tests. The A endpoint kernel is centered and
even. Its finite rate and fixed q band give all needed second moments.

Position and Galilean identities remain exact:

    Xhat_u=X_0+integral_0^u M_r d tau_0(r),
    d(Xhat_u-tau_0(u)M_u)=-tau_0(u)dM_u.                 (NAC4)

Here M and the Galilean pair have genuine finite jumps on the range.
Their predictable quadratic variation has a continuous du part AND
the A-jump covariance measure proportional to d tau_0. A covariance
rectangle using only the non-A Gram must retain the associated finite
A collision/current term. There is no claim that the old fully filled
continuous-martingale equation remains unchanged.

## NAC3. The conditional future-birth remainder has the deterministic cap

Fix terminal t and age scale h. In the filtration H_s from NAC1 set

    B_s^t=E[Z_h(t)|H_s],
    R_s^t=B_s^t-e^(-(t-s)/h)Z_h(s).

The accepted-birth compensator remains a_s ds, so TSC's exact formulas
hold CONDITIONAL on N_0:

    R_s^t=(1/h)E[integral_s^t e^(-(t-r)/h)a_r dr|H_s],
    dR_s^t=dM_s^(R,t)-(1/h)e^(-(t-s)/h)a_s ds,
    0<=R_s^t<=a_max(1-e^(-(t-s)/h)),       R_t^t=0.        (NAC5)

On any terminal physical strip [t-epsilon,t], 0<epsilon<=t, put

    K=a_max(1-exp(-epsilon/h))
       <=a_max min(epsilon/h,1).                         (NAC5a)

The process is bounded by K, and its finite
drift makes the martingale part square integrable. FEB1 therefore gives

    E[A_Phi(R^t;[t-epsilon,t]) | N_0] <= K.               (NAC6)

This budget includes the non-A predictable jump entropies, the A jump
entropies, and any other martingale entropy bracket. No part of the
A range jumps has been removed to obtain it.

At a non-A time, known in the conditioning, the drift in NAC5 has no
atom. Hence the conditional mean of the post-jump R equals its
pre-jump value. Fill that jump using the endpoint posterior of post-jump
R. FEB3/EWB give its additional current energy at most twice its
physical jump Bregman. Extra original endpoint revelations can only
increase the omitted entropy. Summing all such non-A intervals yields

    E sum_(non-A intervals in strip)
               integral J_R^T C^(-1)J_R/dnu_R <=2K.       (NAC7)

There is NO mean source at a non-A left edge: the conditional endpoint
mean is R_pre because that physical time is predictable after N_0 is
fixed. The global R equation still retains its negative drift on
d tau_0 and its finite A jumps on that same clock range.

The old terminal weight has posterior
`G_s^t=2-exp(-lambda_A(t-s)/2)W_s` in H_s, because future A counts
remain Poisson. It is constant inside every non-A bridge. Thus its
additional non-A bridge current is zero. Within such a bridge the full
recent terminal weight is `exp(-(t-s)/h)Z_h(s-)+R_u^t`; its extra
current is exactly J_R. Its population dominates nu_R, so NAC7 also
bounds the relative extra current of the full recent/whole family.
Common positive observation preserves this energy bound.

## NAC4. The WIC weight-variation term has the same localized budget

At a non-A bridge, the predictable recent background
`c=exp(-(t-s)/h)Z_h(s-)` is nonnegative and constant. The two endpoint
posterior values are c+R_post and c+R_pre. The logarithmic Bregman
contracts under adding a common nonnegative background:

    D_Phi(c+y,c+x)<=D_Phi(y,x),
    D_Phi(y,x)=y log(y/x)-y+x.                            (NAC8)

This is the scalar log-sum inequality, including its extended-value
zero convention. Since R has equal conditional means at the two
non-A endpoints, the WIC conditional entropy increase for the full
terminal recent weight is at most the R jump Bregman. Therefore

    E sum_(non-A bridges in strip) I_1 <=K.              (NAC9)

WIC2 pays the corresponding current-fraction entropies I_u, and WIC12
pays the extra half-current. Their TOTAL strip errors are O(K),
uniform in the spatial Gaussian observation width. After a strip
average they are bounded by C min(1/h,1/epsilon). In particular a
fixed physical strip has an O(1) total budget uniformly as h goes
to zero. The positive anti-heat
Fisher sign and the true entropy endpoints in WIC13 are unchanged.

## NAC5. The exact finite A range term before estimating it

At an A event at physical s<t, put

    eta=exp(-(t-s)/h),       gamma=exp(-lambda_A(t-s)/2),
    B_pre=eta Z_h(s-)+R_pre,
    B_after=B_circ+eta b_s/h,
    B_circ=eta Z_h(s-)+R_after,
    G_pre=2-gamma W_pre,
    G_after=2-gamma W_pre/2.                             (NAC10)

In particular `G_pre<=G_after<=2G_pre`. The terminal-weighted product
formula uses B_AFTER and G_AFTER multiplying the state increment:

    E[B_after(phi_after-phi_pre)],
    E[G_after(phi_after-phi_pre)].                       (NAC11)

It is incorrect to replace these by B_pre and G_pre without the jump
cross terms. Splitting off eta b_s/h leaves the explicit current-birth
source `eta(S_tr-S_in)/h`, as in TSC. It is retained for cancellation
with the incoming terminal-parameter source in that diagonal identity.

The remaining finite A term is the state increment with weights
B_circ and G_after. Its observed entropy production can be bounded
without spatial derivatives, as proved next. The bound uses FEB's A
jump entropy and does not pretend that this post-weighted operator is
the original collision operator on n_s^t.

## NAC6. A convex perspective bound for the finite A nonbirth term

Condition on N_0 and a physical pre-time s. Average over the actual
incoming histories, the A mark with its probability kernel
`nu_A/lambda_A`, and the actual endpoint/other original data. Apply
one common strictly positive observation kernel to state; it may be
the full Gaussian covariance used by the conditioned rectangle.
At an A time that covariance is the same before and after the jump,
since it depends only on N_0 and the physical time.

Let (m,n) be the PRE-state observed measures with weights G_pre,B_pre.
Let (m_out,n_out) use the SAME PRE-state but weights G_after,B_circ.
Let (m_in,n_in) use the POST-state with those same latter weights.
The finite A nonbirth operator is
`lambda_A[(m_in,n_in)-(m_out,n_out)]`. We have

    m<=m_out<=2m,
    n_in<=(1/h+K)m_in,       n_out<=(1/h+K)m_out.          (NAC12)

Use the homogeneous entropy `H(m,n)=integral n log(n/m)` and its
nonnegative Bregman divergence D_H. The identity for its derivative
at the CURRENT pair gives

    DH_(m,n)[(m_in,n_in)-(m_out,n_out)]
       <=H(m_in,n_in)-H(m_out,n_out)
                                     +D_H((m_out,n_out);(m,n)). (NAC13)

The omitted term is `-D_H((m_in,n_in);(m,n))<=0`. Pointwise,

    D_H((m_out,n_out);(m,n))
      =n_out log(n_out/n)-n_out+n
          +n_out log(m/m_out)+(m_out/m-1)n
      <=D_Phi(n_out,n)+n.                               (NAC14)

The favorable sign of log(m/m_out) and the factor-two bound in NAC12
are essential. The log-sum/data-processing inequality for the common
PRE-state observation, followed by NAC8, yields

    integral D_Phi(n_out,n)
       <=E D_Phi(B_circ,B_pre)
       <=E D_Phi(R_after,R_pre).                        (NAC15)

Here the expectation includes the normalized A event kernel. The
shared background is eta Z_h(s-); it may be arbitrarily large below
the cohort cap, but adding it cannot increase this Bregman.

Finally, H(m_in,n_in)<=mass(n_in) log_+(1/h+K), while
H(m_out,n_out)>=-mass(m_out)/euler. Conditional on N_0, NAC2 gives
`E Z_h(s)<=a_max`; R_after<=K and G_after<=2. Consequently all masses
in these bounds are uniformly controlled by a structural constant
for every epsilon<=t and 0<h<=1, since K<=a_max. This mass estimate
uses the SAME actual A-Palm family as all three observed pairs:
the incoming history has its ordinary conditional law because the
A event rate is deterministic after N_0 is fixed; only its outgoing
endpoint is sampled from the actual row kernel. Thus
`E_A Z_h(s-)=E[Z_h(s-)|N_0]<=a_max`, while the pointwise post-event
bound `R_after<=K` needs no Palm averaging. Combining NAC13--15 gives
the finite A nonbirth
entropy production upper bound

    P_A,circ(s,t)
      <=C lambda_A[1+log(1/h)]
          +lambda_A E_A D_Phi(R_after,R_pre).            (NAC16)

The possible zero values are handled by positive entropy regularization
and the extended logarithmic Bregman; FEB ensures integrability of the
last positive term. No negative logarithm at a zero recent density is
estimated by an unsupported pointwise lower bound.

Integrating over the terminal strip, compensating the A jumps, and
using their nonnegative share of NAC6 proves

    integral_(t-epsilon)^t P_A,circ(s,t)ds
       <=C epsilon[1+log(1/h)]+K.                        (NAC17)

This bound is conditional on every admitted N_0 and therefore also
holds after clock averaging. It is uniform in every strictly positive
spatial Gaussian observation width. The observation need not be a
convolution with a fixed row-independent transition kernel; only the
same positive state observation before and after the A event was used.

## NAC7. Paid terms and exact remaining obligation

The reduced-clock transfer now pays the following actual terms on a
terminal strip: non-A future-birth Doob currents and WIC weight-variation
terms by O(K), with K=a_max(1-exp(-epsilon/h)); the finite A nonbirth
entropy production by O(K+epsilon log(1/h)); and the explicit receiving-minus-incoming
birth source through TSC's diagonal source conversion. The whole
denominator and all A range jumps remain present.

The last source conversion is still ordered at fixed positive base
observation. NAC17 itself introduces no spatial derivative constant,
but does not erase the current-birth source before that conversion.
Nor does the reduced clock change the unweighted physical equations
or allow one to claim that the operational process has no range jumps.

What remains in WIC13 is the predictable incoming-HISTORY contribution
`W_theta(q ell_*)[H_pre+N]` for non-A bridges, together with the actual
terminal spatial entropy edge and the positive anti-heat Fisher sign.
Removing a finite A channel leaves the same small-q stable clock
asymptotics, so merely summing that history term remains critical in
the physical lag. The new localized budget pays terminal-weight and
finite-source errors; it is not a bound on that remaining history term
or a complete DLG current estimate.
