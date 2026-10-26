# Actual pressure resets with a common Galilean phase

Date: 2026-10-25. Author: /root/solution_overlap.
Status: auxiliary derivation, author checked; independent review requested.

This strengthens the choice of observable in PWR. All original jumps before
and after the reset remain in the actual process. The proved common measure
is a reset record in Galilean coordinates; it is not asserted to be the
actual process's law at a later deterministic horizon.

Clock convention: GPR1--3 are written with forward transport dX_t=V_t dt
and an absolute clock t. For the near-extremal BACKWARD comparison from a
physical start time s_i, write s=s_i-r, dX_r=-V_r dr, and record
Y=X_r-U s. Then d(X_r-u s)/dr=-(V_r-u). The shifted clipped-moment and
coarea proofs below have the same bounds with the orientation reversed.
Both labels must use this same absolute physical clock s, not their separate
elapsed clocks r. The crossing endpoint margins must be checked in that
absolute-clock geometry. Capped near-extremal energy applications below
use this backward version and the CLR hypotheses.

## GPR1. Receiving-velocity-dependent pressure clock

Work in one spatial dimension with sigma in (0,2), original increment-even
kernel between lambda|w|^(-1-sigma) and Lambda|w|^(-1-sigma), and the same
stopped Dynkin/marked-path interface as PWR. Stop before leaving |V|<R or
the chosen interior space-time cylinder. Let H(u)du be a bounded probability
density supported in [-r,r], where r<R, and put D=R+r. A BV gate a satisfies
0<=a<=1. Until the first designated reset, add the jump intensity

    j(t,x,v,u)=q a(t) (v-u)^2 H(u)/D^2.                (GPR1.1)

Disable this extra mechanism after its first reset. Its total rate is

    h(t,v)=q a(t) integral (v-u)^2 H(u)du/D^2 <= q.

The added receiving density satisfies j<=A K with

    A=q ||H||_infinity D^(1+sigma)/lambda.             (GPR1.2)

All H marks at an active reset must be admitted by the success rule, exactly
as required in the repaired PWR2. In particular a velocity-domain exit rule
with H strictly inside the domain does not filter the receiving mark.

Before the first reset the independent-proposal representation follows the
original law, with survival factor

    xi_t=exp[-integral_0^t h(s,V_s)ds].

At the reset time S with receiving velocity U, record

    Y=X_S-U S,     U.

The exact successful record law, in variables (t,y,u), is

    mu(dt,dy,du)
       =(q/D^2) a(t) H(u)
          E[xi_t (V_t-u)^2 1_{t<tau}
                           delta_{X_t-ut}(dy)] dt du. (GPR1.3)

The receiving mark is not independent of the pre-reset velocity: its
conditional density is proportional to (v-u)^2 H(u). Formula GPR1.3 keeps
this dependence, rather than incorrectly treating U as a fresh H mark.

## GPR2. Uniform BV density for each receiving velocity

For fixed u in [-r,r] and a real BV clock test psi, define

    M_{u,psi}(B)=E integral_0^tau
          xi_t psi(t)(V_t-u)^2 1_{X_t-ut in B}dt.

It has a signed BV spatial density m_{u,psi}, with

    ||m_{u,psi}||_infinity+||D_y m_{u,psi}||_TV
       <= C[ D||psi||_infinity+D TV(psi)
               +(qD+C_sigma Lambda D^(1-sigma))||psi||_L1 ],
                                                               (GPR2.1)
    ||m_{u,psi}||_L1 <= D^2||psi||_L1.              (GPR2.2)

The constants are uniform in u and in all microscopic coefficient scales.
To prove this, choose a smooth bounded clipped affine function ell_D with
ell_D(z)=z for |z|<=D, and test stopped Dynkin with

    xi_t psi(t) F(X_t-ut) ell_D(V_t-u).

Before the stop, the transport term is

    xi_t psi(t) F'(X_t-ut)(V_t-u)^2.

Increment evenness and the full stable upper bound give
|L ell_D(V-u)|<=C_sigma Lambda D^(1-sigma), including the large-jump tail.
All other terms are the bounded stopped endpoints, the BV clock variation,
and the bounded hazard term. Thus D_y M_{u,psi} is a finite measure with
the displayed bound. Mollification gives the BV density, exactly as in
PWR1. This does not condition out the original small jumps.

In particular the (Y,U) marginal of GPR1.3 has density

    zeta(y,u)=(q/D^2) H(u) m_{u,a}(y),              (GPR2.3)

and the time-tested densities have the analogous uniform BV_y estimate
after multiplication by H(u). The joint measure in (t,y,u) need not have
a joint Lebesgue density as a consequence of this argument alone.

## GPR3. Actual common Galilean phase and likelihood cap

Suppose an actual original-law event G of probability at least p has a
crossing leg [t_1,t_2] before tau, on which

    V_t>=c_*>r,     a(t)>=a_*>0,
    X_{t_1}+r t_1<inf I,
    X_{t_2}-r t_2>sup I.                            (GPR3.1)

Then EVERY u in [-r,r] has a crossing of I by X_t-ut, with derivative
V_t-u>=c_*-r. For Borel E subset I, the monotone coarea formula gives

    integral_{t_1}^{t_2}(V_t-u)^2
                       1_{X_t-ut in E}dt >=(c_*-r)|E|.

Since xi_t>=exp(-qT), the record density satisfies

    zeta(y,u)>=c_0 1_I(y)H(u),
    c_0=q exp(-qT)a_*(c_*-r)p/D^2.                  (GPR3.2)

The event can be supplied by the same finite large-jump skeleton and
retained small-jump martingale control used in PWR3, with endpoint margins
enlarged by r t_1 and r t_2. Its probability and the available interval I
must be checked in the chosen source cylinder; no universal crossing
geometry is being asserted for arbitrary parameters.

Apply the CLR likelihood cap with threshold C_cap, using the compatible
marked reference construction of RCE3/PWR4. The added rate is at most q,
and GPR1.2 gives the same cap-loss estimate

    epsilon_cap<=exp(AqT)/C_cap.                     (GPR3.3)

Before the first reset, a cap is a pre-reset functional of the original
path. Include a reset which itself triggers the cap; then every receiving
mark is admitted there, and the capped successful record is literally a
submeasure of the uncapped record. The record removed by a prior cap has
total mass at most epsilon_cap. Its record distribution need not factor
in u, but the submeasure assertion is all that is needed next.

For two labeled starting laws with the same crossing lower bound, write
zeta_i^cap for their capped Galilean record densities. The two removed
densities have integral at most epsilon_cap each. Since both uncapped laws
dominate c_0 1_I(y)H(u)dydu, their capped laws have a common submeasure of
mass at least

    c_0 |I|-2epsilon_cap.                            (GPR3.4)

This follows pointwise from
min(zeta_0^cap,zeta_1^cap)>=c_0 1_I H
  -(zeta_0-zeta_0^cap)-(zeta_1-zeta_1^cap),
then integration. One may take the positive part before integrating.
Choose the cap to keep this mass structurally positive. Capped source
energy and endpoint-gap bounds remain the linear CLR bounds because the
actual added intensity is nonnegative and bounded by A K.

## GPR4. What clock variation now means

At a fixed prospective horizon T_*, the map

    (y,u) -> (y+uT_*,u)

sends the common Galilean record measure to a common FREE-TRANSPORT terminal
phase measure. The actual full-noise process after its reset generally does
not follow this map. It is only a deterministic transformation of the
record, not a replacement law for the process.

For a classical solution define

    g(t,y,u)=f(t,y+ut,u).

Its exact time derivative at fixed (y,u) is

    partial_t g(t,y,u)=(L f+h)(t,y+ut,u).            (GPR4.1)

Thus the remaining clock comparison in these coordinates is collision and
source variation. The direct transport clock encoding in NCE does not by
itself obstruct it. For example, NCE's Cauchy wave becomes a fixed cosine
phase in (y,u), with only its dissipative amplitude changing in t.
GPR4.1 is an identity for the physical-time solution, not the bounded
residual of its stopped backward comparison generator.

No estimate of the integral of Lf along these deterministic Galilean rays
has been proved from the available actual-law Gamma energy. The operator
has infinite total jump rate, so |Lf|<=C sqrt(Gamma f) does not follow by
an unweighted Cauchy--Schwarz argument. Nor may one transfer original
noise to a free flight using a small-displacement or convex-order bound.

The concrete remaining lemma is therefore: control the difference of the
two clock averages of g over a positive common Galilean record submeasure
by the near-extremal actual-law gap/energy and the bounded source, retaining
the original residual jumps. GPR supplies the exact common measure and
coordinate for that proposed estimate; it does not supply the estimate.
