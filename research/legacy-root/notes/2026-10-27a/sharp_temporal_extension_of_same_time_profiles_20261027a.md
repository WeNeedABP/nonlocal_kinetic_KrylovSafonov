# Sharp temporal extension of the same-time failure profiles

Date: 2026-10-27. Author: /root/viscosity_approximation.
Status: complete auxiliary theorem, author checked; independent review
requested. This strengthens STF's temporal bridge to a constant
1+O(alpha), uniformly as alpha decreases to zero. It does not prove
overlap of the actual projected occupation laws.

Input: STF, `same_time_sharp_failure_profiles_20261027a.md`
(substantive frozen version `13af34dfef791bb2d2ff03f3a6b14ffc1cb20e43`),
whose full same-time normalization and homogeneous viscosity inequalities
are retained. The extension of the logarithmic record lemma uses LNM,
`logarithmic_near_meeting_budget_20261027a.md`
(`984b9a4fe173fcb33546a62e9c9fc709963c1ac1`).

## STE1. Precise sharp interpolation statement

Fix 0<sigma<2, put p=1+sigma, and restrict
0<alpha<=alpha_0<sigma/2. Constants may depend on the fixed upper
bound alpha_0, but not on alpha. For definiteness one can take
alpha_0=sigma/4. Use STF's same-time gauge

    rho_0((x,v),(y,w))=(|v-w|^8+|x-y|^(8/p))^(1/8),

and the symmetric spacetime gauge

    rho(z,z')=(|t-t'|^(8/sigma)+|v-v'|^8
             +|x-x'-(t-t')(v+v')/2|^(8/p))^(1/8).

Let u be continuous on a whole phase-space time strip, obey the
same-time bound

    |u(t,x,v)-u(t,y,w)|<=rho_0((x,v),(y,w))^alpha,

and satisfy the viscosity sandwich

    M^-_sigma u-H<=Tu<=M^+_sigma u+H,
    T=partial_t+v dot D_x,       H>=0,

throughout its time interior. The extremal normalization is the same
as STF; sigma and the ellipticity bounds are fixed. Then for any two
times and phase points in that strip,

    |u(z)-u(z')|<=(1+C alpha)rho(z,z')^alpha
                                               +H|t-t'|. (STE1.1)

A top-time point where only a continuous trace is given is included by
approaching from the past. In particular STF's ancient homogeneous
profiles satisfy the full spacetime seminorm bound 1+C alpha.
The coefficient is not asserted to be exactly one.

No separate global time-growth assumption is needed: on each compact
time interval u(t,0,0) is bounded by continuity, and the stated
same-time modulus controls all other phase points.

## STE2. A small-amplitude characteristic penalty

Choose q with alpha_0<q<sigma, for example q=sigma/2 in the
definite alpha_0=sigma/4 choice, and set

    phi_gamma(z)=(1+|z|^2)^(gamma/2)-1.

There is K depending only on q,p,d such that for every X,V and every
0<alpha<=alpha_0,

    rho_0((X,V),0)^alpha
       <=1+alpha K[phi_q(V)+phi_(q/p)(X)].               (STE2.1)

For R=rho_0((X,V),0)<=1 this is immediate. For R>=1, concavity of
s^(alpha/q) gives

    R^alpha<=1+(alpha/q)(R^q-1).

The continuous ratio of R^q-1 to phi_q(V)+phi_(q/p)(X) is bounded on
R>=1: the denominator stays positive on the unit gauge sphere and has
the same controlling growth at infinity. This proves (STE2.1).

Fix an earlier time, use a Galilean translation to make its reference
point (0,0,0), and let tau denote elapsed time. For a scale r>0 define

    Pi_r(tau,X,V)=alpha K r^alpha
       [phi_q(V/r)+phi_(q/p)((X-tau V)/r^p)].             (STE2.2)

Unlike STF's fixed phase penalty, this penalty is characteristic-invariant:

                       T Pi_r=0.                       (STE2.3)

It also vanishes on the central free characteristic X=V=0. Its alpha
prefactor is the reason the final temporal constant is sharp to O(alpha).

## STE3. The collision bound is global in the winning phase point

For every 0<gamma<min(2,sigma), the elementary estimate

    |delta_w^2 phi_gamma(z)|<=C_gamma min(|w|^2,|w|^gamma)

holds uniformly in z. For small w use the globally bounded Hessian.
For large w, split |z|<=2|w| and its complement; in the latter use
the Hessian bound C(1+|z|)^(gamma-2). Integrating the displayed bound
against the stable kernel gives

              sup_z |M^+ phi_gamma(z)|
                  +sup_z |M^- phi_gamma(z)|<=C.          (STE3.1)

The same estimate applies to q and q/p. Scaling the two terms of
(STE2.2) separately gives, at EVERY X,V,

    |M^+ Pi_r|+|M^- Pi_r|
       <=C alpha r^(alpha-sigma)
                         [1+(|tau|/r^sigma)^sigma].      (STE3.2)

Here the second velocity jump changes X-tau V by -tau w. Its scale
factor is (|tau|/r^p)^sigma. On 0<=tau<=r^sigma the right side is
at most C alpha r^(alpha-sigma).

No structural bound on the positions of maximizing points is required.
Their existence is enough: q>alpha makes Pi_r coercive relative to
the global same-time alpha growth, uniformly on each compact time
interval. This avoids the loss that would result from estimating a
transport derivative at distant phase winners.

## STE4. Scalar envelope comparison and a direct endpoint evaluation

For 0<=tau<=T_0<=r^sigma put

    m_r^+(tau)=sup_(X,V)[u(tau,X,V)-Pi_r(tau,X,V)],
    m_r^-(tau)=inf_(X,V)[u(tau,X,V)+Pi_r(tau,X,V)].

The coercivity just noted makes both envelopes continuous, with extrema
in one compact phase set on this time interval (the set may depend on
alpha,r,T_0). An upper scalar test for m_r^+, plus Pi_r, touches u from
above at a winning phase point. The global phase maximum bounds every
receiving velocity by the same test. Monotonicity of the nonlocal
extremal operator, (STE2.3), and (STE3.2) therefore give

    (m_r^+)'<=C alpha r^(alpha-sigma)+H.

The lower envelope gives the reverse bound. These are ordinary scalar
viscosity inequalities, so their one-dimensional comparison applies.
The globally smooth penalty has integrable q-growth; alternatively one
may retain the actual nonlocal tails in the touching test and dominate
them by the global penalty using its defining maximum/minimum.

At tau=0, (STE2.1) gives the SHARP initial envelope errors

    m_r^+(0)<=u(0,0,0)+r^alpha,
    m_r^-(0)>=u(0,0,0)-r^alpha.                           (STE4.1)

Now evaluate at an arbitrary final phase point (X,V). Choose

    r=max(T_0^(1/sigma), |V|, |X-T_0 V|^(1/p)).            (STE4.2)

Unless the two points coincide, r>0. Both final penalty arguments in
(STE2.2) have magnitude at most one, so its final value is at most
C alpha r^alpha. The accumulated envelope source is also at most
C alpha r^alpha+H T_0. Thus, directly, without adding two separate
Holder differences,

    |u(T_0,X,V)-u(0,0,0)|
                         <=(1+C alpha)r^alpha+H T_0.     (STE4.3)

Undoing the Galilean translation, r is the maximum of
|dt|^(1/sigma), |dv|, and |dx-dt v_final|^(1/p). If R is the symmetric
gauge in STE1, then

    |dx-dt v_final|
       <=|dx-dt(v_initial+v_final)/2|+|dt||dv|/2
       <=(3/2)R^p.

Hence r<=(3/2)^(1/p)R. This fixed factor raised to alpha is
1+O(alpha), uniformly in the stated range. Absorbing it in the
constant proves (STE1.1). At identical times the original sharper
same-time hypothesis is already available.

## STE5. Logarithmic separation now permits different physical times

For an STF profile, take a receiving mean over any fixed probability
law supported on bounded absolute velocities |v|<=R_v. Apply any one
fixed nondecreasing clipping/affine range map with Lipschitz constant
at most one to u first, so that the mean m_alpha takes values in [0,1].
For l=|t-s|+|x-y|<=1, the same-velocity gauge obeys

    rho((t,x,v),(s,y,v))<=C_(R_v) l^(1/p).

Equation (STE1.1), with H=0, consequently gives

    |m_alpha(t,x)-m_alpha(s,y)|
                           <=(1+C alpha)l^(alpha/p).     (STE5.1)

The constant is uniform as alpha tends to zero. A joint TVA/TRC
approximation with compact receiving error o(alpha) adds only an
O(alpha) error, exactly as in LNM. For l>=1 boundedness of the mean
supplies the trivial bound.

Therefore LNM1--LNM3 hold for a positive record measure on (t,x,s,y),
with no requirement t=s, provided the records stay in one fixed compact
region, their total masses are bounded above by the same fixed M_0,
and their two marginal deficits are still at most D alpha. The mass
bound pays the O(alpha) modulus and compact-approximation debit; the
deficit condition alone would not pay it for arbitrarily large masses.
Replace LNM's spatial distance by

                          l=|t-s|+|x-y|.

In particular every such fixed-mass record has a uniform truncated
logarithmic moment bound

    integral min(log_+(1/l),p/alpha) <=C,

and a positive lower bound on its bounded spacetime transport cost.
The same Dini restriction applies to one common record across scales.

An overlap after erasing time does NOT by itself give a contradiction:
the time difference remains explicitly in l. The strengthened lemma
does remove any need to assume an additional sharp temporal modulus
when a proposed record controls that time difference.

## STE6. A direct two-anchor range and an improved clipping tail

For the normalized STF profile, u(0,0,0)=0 and
u(0,x_*,v_*)=1 with unit same-time separation. If R>=2 dominates the
two symmetric gauge distances from z to these anchors, (STE1.1) gives

    1-(1+C alpha)R^alpha <=u(z)<=(1+C alpha)R^alpha.

Since R^alpha-1<=alpha log(R)R^alpha, its distance outside [0,1]
is bounded by

                 C alpha(1+log R)R^alpha.                (STE6.1)

On any fixed compact time/spatial strip, this yields for all velocities

    dist(u(t,x,v),[0,1])
       <=C alpha[1+log(2+|v|)](2+|v|)^alpha.             (STE6.2)

Thus a constant clipping interval chosen to contain the entire
|v|<=R equation neighborhood has width enlargement
C alpha(1+log R)R^alpha. It leaves u unchanged there. For base
velocities in a fixed inner ball, the remote-tail source change under
that clipping is at most

                 C alpha(1+log R)R^(alpha-sigma),         (STE6.3)

uniformly for alpha<=alpha_0<sigma and large structural R. Indeed the
changed receivers are outside the large ball, and integration of
log(r) r^(alpha-sigma-1) gives the displayed bound with structural
denominators sigma-alpha. This is a valid two-sided tail payment.
Clipping to [0,1] inside the equation region is not asserted to
preserve both viscosity inequalities.

This direct sharp-anchor range supplements WCR's weighted-extrema
range and improves its far-velocity growth bookkeeping. It supplies
no new overlap lower bound, no uniform approximation cutoff, and no
resolution of the target on its own.
