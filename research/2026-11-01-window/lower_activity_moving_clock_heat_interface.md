# Which heat pair actually occurs in the moving-clock argument?

Date: 2026-11-01. Author: `/root/lower_activity`.
Status: exact interface identities and one-sided defect bounds written;
independent audit pending. A static HSR coercivity theorem is assumed
only where explicitly stated. The unrestricted target remains open.

Inputs: MFC `stable_diagnostic_moving_future_clock.md`; HSR
`stable_diagnostic_heat_scale_reduction.md`; RAC/RDG/PWH/FPB. Physical
coordinates are (x,v), free flow is F_l(x,v)=(x+l v,v), and

    L_l=(-l I,I)^T.

The distinction between an atom at CURRENT time and an atom at TERMINAL
time is essential. Their heat directions are different.

## MHI1. Exact current-atom incoming pair

Fix current physical time s and terminal time t>s. Condition on the
remaining future non-A clock omega in (s,t], excluding an impending
q atom at s. Let K0 be the common observation associated with omega,
including its future Gaussian covariance and the fixed CURRENT-velocity
rational factor p_R. Current physical histories have their actual law;
the exogenous future clock is independent of those histories.

For the USP old weight, the terminal conditional expectation is

    alpha=2-gamma W_s,       gamma=exp(-lambda_A(t-s)/2).

It does not depend on whether the non-A q event is inserted. The same
is true componentwise for TCP's summed old weights. For the recent
weight write

    beta0=eta Z_h(s)+R0,       eta=exp(-(t-s)/h),
    beta_q^-=eta Z_h(s)+Rq^-,
    Rq^-=integral R_after(history,w;omega) k_q(history,dw).

The endpoint law k_q is the ACTUAL bounded Gaussian-tilt endpoint row,
with its history-dependent transformed clock size. Both R0 and Rq^-
are future-birth conditional expectations and lie in [0,K], where
`K=a_max(1-eta)`. They need not agree. Inserting q changes the later
state and hence later accepted source events.

Let M0=(m0,n0)=K0 applied to the alpha,beta0 weighted incoming laws, and
define the signed incoming remainder measure

    e_q=K0 E[(Rq^- -R0)delta_(X_s,V_s)].

Writing rho0=K0 Law(X_s,V_s), one has

    |e_q|<=K rho0,       m0>=rho0.                    (MHI1)

The impending atom contributes covariance theta q L_0 L_0^T, so with
G_q=Gaussian heat of variance theta q in CURRENT v,

    M_q^- = G_q [M0+(0,e_q)],
    m_q^-=G_q m0.                                    (MHI2)

Thus the old incoming pair component is exactly common heat. The recent
component is common heat plus an actual q-dependent future-row response.
Replacing M_q^- by G_q M0 is not an identity.

## MHI2. The current-velocity response has a paid one-sided defect

Despite MHI2, its negative effect on an incoming Bregman gain is paid
at the fixed rational observation. Every positive density f observed
through K0 obeys

    |D_v f|<=C_R f,       |D_v^2 f|<=C_R f.

These follow by differentiating p_R before the positive Gaussian
convolution and mixture. Consequently, for r0=n0/m0 and
`r_q=(G_q n0)/(G_q m0)`,

    |log(r_q/r0)|<=C_R q,
    |r_q^(p-1)-r0^(p-1)|<=C_R q h^(1-p), 1<p<=2.     (MHI3)

Constants are uniform in spatial blur and in the OTHER future covariance,
for q in the fixed upper-q range. One proof uses
`|Delta_v f|<=C_R f` and the heat equation to obtain
`exp(-C_R q)f<=G_q f<=exp(C_R q)f`, then takes ratios. The power cap
`r0<=C/h` supplies the second estimate. Positive common regularization
`n0 -> n0+delta m0` justifies the logarithmic statement at zero ratios.

Let H_phi(M)=integral m phi(n/m). Because M_q^- and G_qM0 have the SAME
old component G_qm0, convexity gives the exact one-sided comparison

    B_H(M_q^-||M0)-B_H(G_qM0||M0)
      >= integral (G_q e_q)[phi'(r_q)-phi'(r0)].        (MHI4)

The discarded term is
`integral (G_qm0) D_phi(r_q+(G_qe_q)/(G_qm0),r_q)>=0`.
No smallness or q-continuity of Rq^- -R0 is assumed. Equations MHI1--4
therefore imply

    B_H(M_q^-||M0)>=B_H(G_qM0||M0)-C_R K q mass(rho0)       (log),

    B_H(M_q^-||M0)>=B_H(G_qM0||M0)
                     -C_(R,p) K q h^(1-p) mass(rho0)       (power). (MHI5)

Since alpha=sigma/2<1,
`integral_(0,qmax] q nu(dq)<infinity`. These defects are summable over
the entire lower-activity clock. A proposed bound on the squared
add-one response is NOT needed for this one-sided current-v comparison.

The corresponding linear heat-deletion defect is paid too:

    DH(M0)[(I-G_q)(0,e_q)]
                 =integral e_q (I-G_q)phi'(r0).       (MHI6)

Velocity derivatives of log r0 are bounded uniformly; derivatives of
r0^(p-1) are bounded by C_R h^(1-p). Thus MHI6 has the same absolute
O(Kq) logarithmic, respectively O(Kq h^(1-p)) power, bound as MHI5.

At fixed h, K<=C(t-s)/h. After averaging a strip of width epsilon,
these defects tend to zero with epsilon, uniformly in spatial blur.
The actual postweighted endpoint current is a DIFFERENT term. Its
predictable part has RAC's centered O(q) bound; its future-remainder
part is paid by FPB/RAC's actual endpoint-posterior current budget
`C_R K sqrt(S_strip)`. These source/current terms are retained rather
than identified with e_q.

## MHI3. What a static HSR theorem would give here

Suppose HSR gives, on this same heat direction and upper-q range,

    integral B_H(G_qM0||M0)nu(dq)
         >=c integral [H(M0)-H(G_qM0)]nu(dq)-E_coarse,

with an explicitly paid coarse error. Since J_q=L_q+B_q, putting
`kappa=c/(1+c)` gives

    integral B_static >=kappa integral J_static
                                      -E_coarse/(1+c).

Using MHI5--6 in MFC4 transfers this strict fraction to the ACTUAL
current-atom Gaussian heat term, with the displayed summable defects.
This is a legitimate conditional algebraic implication.

However the same rational velocity bounds already give

    0<=J_static(q)<=C_R q mass(n0)                 (log),

with the corresponding capped power factor. For example, move G_q to
the logarithmic entropy test and use the bounded velocity Hessian of
log r0; the old test r0 has `|D_v^2 r0|<=C_R r0` and rational moderation.
Thus the total current-v heat budget is already finite uniformly in
the spatial blur. A strict fraction of this budget does not control
the spatial entropy divergence. MHI3 is NOT the desired strict physical
discounted-entropy inequality.

## MHI4. The expensive TERMINAL atom is an exact common heat pair

Now fix current s<t and insert a non-A q atom at the TERMINAL endpoint
t, while holding all clocks in (s,t) fixed. In current coordinates its
Gaussian observation direction is L_(t-s), which has a spatial component.

There is no future-row remainder defect at this endpoint. The physical
terminal weights are

    G_t=2-W_t,
    Z_h(t)=h^(-1)sum_(A births u<=t) exp(-(t-u)/h)b_u.

A non-A event at t does not change either weight, and no A event occurs
at the same time almost surely. By causality it does not change any
pre-t accepted birth or any pre-t physical history. Its endpoint is
integrated out of terminal weight expectations. Therefore, for the
terminal Doob pair U at current s before that clock addition,

    U_q=G_(theta q)^(L_(t-s)) U                         (MHI7)

EXACTLY. Static HSR can indeed be applied to this pair if its theorem
covers arbitrary priors and this heat direction.

But the terminal variation contributes the actual heat loss

    L_q^(L_(t-s))(U)=H(U)-H(G_(theta q)^(L_(t-s))U),     (MHI8)

with the expensive sign in PWH's endpoint estimate. It does not supply
a negative terminal Bregman term by itself. The negative MFC deletion
term occurs when the atom passes CURRENT physical time, with the
different actual pair and direction in MHI1--3.

At nonzero lag, D_L=-lag grad_x+grad_v. The rational observation only
controls velocity derivatives. It gives no spatial-blur-uniform bound
for D_L log r or D_L^2 log r. Consequently the O(q) argument of MHI2
cannot be applied to the tilted terminal direction.

## MHI5. The precise unmatched same-law prior

Let r>s and l=r-s. For the actual kinetic path, free-flow pullback gives
the exact identity

    F_(-l)(X_r,V_r)
       =(X_s,V_s)+sum_(s<u<=r) L_(u-s) Delta V_u.       (MHI9)

The actual endpoint increments on the right have their history-dependent
bounded Gaussian-tilt laws. In contrast, the auxiliary future observation
at time s adds INDEPENDENT Gaussian increments with covariance

    theta sum_(s<u<=r) q_u L_(u-s)L_(u-s)^T.            (MHI10)

For an additive Gaussian row, conditional on the clock, this distinction
can be handled by an exact Gaussian convolution calculation. For the
unrestricted actual law there is no established equality or entropy
comparison between these two evolving priors. Uniform ellipticity of
the interpolation inside each jump does not make the endpoint sum in
MHI9 equal the Gaussian convolution in MHI10.

This is the missing bridge needed to use a current-v deletion gain to
pay the earlier-state tilted terminal heat edge. A change to free-flow
coordinates changes the observation direction correctly, but it ALSO
changes the physical prior; omitting that second change is the earliest
invalid step in a purely geometric transfer.

## MHI6. Interior insertions expose the unpaid response explicitly

For an inserted atom at an intermediate physical time r with s<r<t,
viewed from the earlier current time s, both difficulties coexist:

* Its observation direction is L_(r-s), with a spatial component.
* It can change accepted births in (r,t], so its incoming terminal
  recent pair includes a signed response e_(r,q), bounded only by
  `K_(t-r) rho_s`, with `K_a=a_max(1-exp(-a/h))`.

The exact convex comparison retains the cross term

    C_(r,q)=integral [G_(theta q)^(L_(r-s))e_(r,q)]
             [phi'(r_heat)-phi'(r0)].                 (MHI11)

The remaining Bregman term is nonnegative, but MHI11 has no known
uniform lower bound after spatial blur is removed. MHI3's velocity
score argument fails precisely because L_(r-s) contains grad_x.
For a quadratic perspective, one sufficient but presently unpaid
replacement is an integrated squared response budget

    integral [G^L e_(r,q)]^2/[G^L m0]

on the SAME actual two-time family, coupled by Cauchy--Schwarz to the
static Bregman term. FLG's finite label-information bound controls
one average Jensen deficit, not this scale-resolved add-one energy.
FPB controls endpoint innovations conditional on the clock, rather
than this change of the entire future clock configuration.

TCP/SRG's improved source logarithm is also not a bound on MHI11:
that theorem concerns the actual receiving source on its physical
carrier, whereas e_(r,q) is a signed future-source VALUE projected onto
earlier histories. It need not be supported on that carrier at time s.
Moving it back to the source would require the very same actual-law
transport or adjoint comparison that is presently unpaid.

## MHI7. Outcome and next executable action

The actual current-time incoming pair is not exactly common heat, but
its q-dependent Doob remainder has a summable one-sided defect at the
fixed rational current-velocity observation. A static HSR theorem would
therefore apply there with explicit errors. That gain concerns an
already bounded velocity heat budget.

The expensive terminal addition is exact common heat in a TILTED
direction, but no negative Bregman term has been supplied at that
earlier-state prior. Connecting it to MFC deletion needs either a
same-law comparison between MHI9 and MHI10, or a direct estimate of
the intermediate signed response MHI11. These are precise remaining
obligations, not discharged by static HSR, FLG, FPB, or TCP alone.

Next action: formulate and test the proposed same-law comparison at a
finite clock cutoff while retaining the pulled-back actual prior and
terminal weights. In a candidate limiting proof, identify the exact
estimate that is uniform in the cutoff AND spatial observation width;
a finite product of bounded Gaussian-tilt likelihood constants is not
such an estimate.
