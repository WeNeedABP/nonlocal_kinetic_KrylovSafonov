# Actual age cohorts in the focal coordinate preserved by tilted heat

Date: 2026-11-02. Author: /root/signed_current.
Status: exact source-Palm extension of ASI, with an age-kernel estimate;
independent audit requested. It supplies concentration in the correct
focal coordinate, not the remaining tilted heat/current bound.

Use the actual source and notation of ASI, including
H=log(1/h), ell=h^theta, (3/2)ell<=l<=2ell, and the same p,q,d=q-p.
Assume the global stable lower floor, or the global-in-state small-mark
floor of FTC. The upper-bound-only parts below are stated separately.

## FAC1. The actual source mark spreads a positive focal projection

At an actual source birth r, write its incoming velocity V_- and
admitted mark W. For an age u>0 and a NONNEGATIVE focal lag a, put

    Y_(u,a)=X_(r+u)+a V_(r+u).

On the genuine event sup_(s<=u)|V_(r+s)-V_r|<=delta,

 |Y_(u,a)-X_r-(u+a)(V_-+W)|<=(u+a)delta.             (FAC1)

The uniformly bounded one-dimensional marginal of W therefore gives,
for each unit e and interval I of radius rho,

 P(e.Y_(u,a) in I | actual source prehistory)
   <=C min(1,rho/(u+a)+delta)+C min(1,u delta^(-sigma)). (FAC2)

This is an actual-path good-event inclusion followed by the uniform
postmark maximal bound. It does not change W and then reuse the same
future noise. In particular no continuity of the row in W is assumed.
With kappa=1/(1+sigma), the upper stable bound alone yields

    P(e.Y_(u,a) in I | source prehistory)
                     <=C min(1,rho/(u+a)+u^kappa)     (FAC3)

for small u, with fixed-horizon constants as in ASI.

The lower-activity PTC focal clock is

    A_(u,a)=integral_0^u (a+u-s)^sigma ds.

It satisfies

    u(a+u)^sigma/(1+sigma)<=A_(u,a)<=u(a+u)^sigma.

For the lower bound, divide by u(a+u)^sigma and use
1-z^(1+sigma)>=(1-z) for z=a/(a+u) in [0,1]. Thus PTC/FTC gives

    P(e.Y_(u,a) in I | source prehistory)
       <=C min(1,[rho/((u+a)u^(1/sigma))]^beta).      (FAC4)

Combining FAC3 and FAC4 by exactly the ASI5 split, now with
r0=rho/(u+a), proves

    P(e.Y_(u,a) in I | source prehistory)
                   <=C min(1,[rho/(u+a)]^gamma),     (FAC5)
    gamma=sigma beta/[sigma+(1+sigma)beta] in (0,1).

This is uniform in a>=0 on any fixed available horizon. For older u
the PTC bound alone supplies the same estimate after enlarging the
fixed constant. Stopped laws that lose the small-mark floor retain
the localization qualification of FTC.

## FAC2. The actual correction has a first-order Pareto age profile

For each fixed finite age horizon T there are c_T,C_T>0 such that

    c_T/[H(u+ell)]<=p(u),q(u)<=C_T/[H(u+ell)],
    c_T ell/[H(u+ell)^2]<=d(u)
                           <=C_T ell/[H(u+ell)^2],  0<=u<=T.  (FAC6)

For p and q, use ASI1 together with
1-exp(-u(1/ell-1)) comparable to min(u/ell,1), and the bounded
factor exp(-u) on this fixed horizon. ASI2 gives the lower d bound.

For its upper bound, when u<=ell simply use d<=q<=C/(H ell).
For u>=ell the exact kernels imply

 d(u)<=exp(-u)/(H u)[1-exp(-l)u/(u+l)]
                           +exp(-(u+l)/h)/[H(u+l)]
      <=exp(-u)/(H u)[l+l/(u+l)]
                           +exp(-(u+l)/h)/[H(u+l)].

Since l is comparable to ell and h<=ell, the first term is bounded
by C_T ell/[H(u+ell)^2]. The second has the same bound because
(u+ell)exp(-u/h)<=C ell. This proves FAC6 without asserting that d
is completely monotone or that its signed derivative is a death rate.

The d-population remains the exact positive correction b built from
the original source births. FAC6 does not replace it by a different
process or independently sampled age.

## FAC3. Cohort concentration on tilted-heat invariant fibers

Integrate FAC5 through the original source-Palm disintegration, whose
accepted weighted intensity is bounded. For the correction population
b_s and each nonnegative focal lag a,

 sup_I b_s({e.(x+a v) in I})
    <=(C/H) min(1,[rho/(a+ell)]^gamma).              (FAC7)

For a>=ell use (u+a)^(-gamma)<=a^(-gamma) and total d-mass C/H.
For a<ell, FAC6 and the three ranges u<rho, rho<u<ell, u>ell
give C rho^gamma/(H ell^gamma), using gamma<1. Capping the integrand
by one covers all rho. Fixed horizon and source constants are retained.

For the logarithmic past and coarse populations n_s and q_pop,s,
the analogous bound is

 sup_I [n_s({e.(x+a v) in I})+q_pop,s({e.(x+a v) in I})]
   <=C rho^gamma/[H(a+ell)^gamma]
                                  [1+log(1+a/ell)]. (FAC8)

It may also be capped by their bounded total mass. For a<=ell this
is ASI's three-range integral with u+a>=u. For a>=ell split at u=a:
the young part costs a^(-gamma) log(1+a/ell), and the older part
costs C a^(-gamma), all divided by H. A fixed finite horizon can
only reduce these integrals.

In particular, when a is comparable to ell, all three populations
obey C/H times the power [rho/ell]^gamma in this focal coordinate.
Common independent additive observations preserve each supremum
bound by translation and averaging, with their actual order unchanged.

The tilted Gaussian direction (-a e,e) leaves x+a v EXACTLY fixed.
Thus FAC7--8 concern its invariant projection, rather than an
unrelated spatial projection. They are actual source-sensitive input
to the remaining heat comparison.

## FAC4. Precise remaining use

These are upper concentration bounds. They do not compare the two
cohort densities on an individual focal fiber, supply a conditional
density in the transverse variable, or bound K_(-a e,e)(n,b).
The counterexample OBL still prevents paying that observed mixing
loss by an unobserved native entropy dissipation through a generic
data-processing assertion. A next successful estimate must use the
joint source-conditioned fiber interaction, while retaining both
chronological endpoints and the original signed physical current.
