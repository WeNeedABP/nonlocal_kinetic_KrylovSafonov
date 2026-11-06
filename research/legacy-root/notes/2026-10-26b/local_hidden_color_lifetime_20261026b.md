# The hidden-color lifetime estimate only needs local velocity closeness

Date: 2026-10-26. Authors: `/root/clock_hessian` and
`/root/clock_hessian/general_prior_passive`.
The parent proposed delaying the lower bound until the selected receiving
velocities remain local; the child supplies the precise stopped estimate.
Status: auxiliary localized extension proved below; separate audit requested.

Inputs: ATC `actual_time_cost_of_periodic_coding_20261026b.md`
(cc0a1f3164caed02c63269cd11d33bc0167f63cc), and HCL
`robust_hidden_color_lifetime_20261026b.md`
(df3b22b442f09195050dfe773ab04297d6542513).

## LHL1. Receiver-local energy lower bound

Use ATC's smooth g, hidden amplitude epsilon and frequency M_H. Let the
bounded observable F satisfy only the LOCAL closeness assumption

    |F(r,y,v)-g(y-rv)|<=epsilon/4
       for 0<=r<=T, y in a fixed spatial region U, |v|<1. (LHL1.1)

Assume the original kernel has its stable lower bound at these prestates.
For every y in U, |v|<1/2 and r>=r_0:=10/M_H,

    Gamma_K(F)(r,y,v)>=c(r M_H)^sigma.                   (LHL1.2)

Indeed the plateau proof selects spatial phase increments with
|u|<=5/M_H. Their velocity realizations w=-u/r satisfy |w|<=1/2 once
r>=r_0. Therefore both v and v+w lie in (-1,1), and (LHL1.1) applies
at both arguments needed in HCL1. The jump leaves y unchanged, so no
closeness outside U is used. All other velocity jumps remain present
in the original nonnegative energy and may simply be omitted from this
lower estimate. Periodicity of g means that the phase y-rv need not lie
in a chosen fundamental period.

## LHL2. Actual stopped duration and the initial layer

Let tau<=T<=1 stop an actual law before its prestate leaves
U x (-1/2,1/2), with its original collision-energy occupation retained.
Then (LHL1.2) gives

    E_original>=c M_H^sigma
                      E[(tau^(1+sigma)-r_0^(1+sigma))_+].             (LHL2.1)

For p=1+sigma>1 and t>=r_0,
(t-r_0)^p<=t^p-r_0^p. Jensen applied to (tau-r_0)_+ therefore implies

    E tau<=r_0+C M_H^(-sigma/(1+sigma))
                              E_original^(1/(1+sigma)).             (LHL2.2)

No survival probability denominator appears. If T<r_0 the same estimate
is simply the trivial E tau<=r_0. The omitted initial layer has length
10/M_H, strictly shorter in order than the kinetic lifetime
M_H^(-sigma/(1+sigma)).

If in addition the true backward-observable/source identity in HCL2 holds
up to this stop, 0<=F<=1, and |h|<=M there, then
E_original<=1+2M E tau<=1+2M. Consequently

    E tau<=10/M_H+C(1+M)^(1/(1+sigma))
                              M_H^(-sigma/(1+sigma)).                (LHL2.3)

The stopped identity must include the actual triggering exit value, or
its separately accounted exit/cutoff terms, exactly as in the repository's
original-energy framework. This note does not assume that killing an exit
silently removes such terms. Its stochastic conclusion is conditional on
the stated identity, while the local pointwise lower bound is unconditional.

## LHL3. Local selected-band current estimate

The prior-uniform FHP bound on N selected coding bands gives
J_coding<=C N E tau. Combining with (LHL2.2) yields

    J_coding<=C N/M_H
          +C N M_H^(-sigma/(1+sigma))
                                   E_original^(1/(1+sigma)).         (LHL3.1)

Only local velocity closeness was needed to obtain this result. Since
M_H=L^(N+1), L>=64, both prefactors tend to zero as N tends to infinity.
Thus the sharp hidden-pattern lifetime obstruction is compatible with a
local kinetic cylinder; requiring closeness at arbitrarily remote receiving
velocities was not essential. It still does not bound arbitrary solutions
that leave this pattern class, or resolve the target Holder estimate.
