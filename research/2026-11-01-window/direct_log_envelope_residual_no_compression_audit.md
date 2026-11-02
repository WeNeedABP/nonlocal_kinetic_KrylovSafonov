# Independent audit of the actual-residual no-compression lemma

Date: 2026-11-02. Auditor: `/root/direct_route/audit_ock`.
Exact source: `direct_log_envelope_residual_no_compression.md`, blob
`b1ed42fe5c5202741f84f83fb5096c9c29e2d7eb`.
The preceding scalar version
`91055838c7bcf26c0a37b906d1965fbde2dc0262` was also audited. The current
version retains that proof and adds the full-dimensional cone argument
in RNC5, checked independently in RNA4 below.

Verdict: **PASS** as the stated conditional contact lemma, including
the full-dimensional directional extension. Both the lower energy bound and its quantitative
inversion are correct. The actual modified transport and source
payment remain conditional, exactly as stated.

## RNA1. Reconstruction of both signed maximizing comparisons

Write s=v_0-c_0, z_+=v_+-v_0. Add optimality of v_0 at c_0 to
optimality of v_+ at c_0+d. The resulting quadratic difference is

    B[(s+w-d)^2-(s+z_+-d)^2+(s+z_+)^2-s^2]
       =2Bs w+B w^2-2Bd(w-z_+).

The joint contact gives p=2Bs, and z_+<=delta. This proves the stated
bound for positive w. For negative w, with z_-=v_--v_0, the same
addition at c_0-d instead gives

    p w+B w^2+2Bd(w-z_-).

Here z_->=-delta and w=-|w|, so this is at most
p w+B w^2-2Bd(|w|-delta). Thus there is no sign loss in RNC3.
Only optimality at the three centers is used; no derivative or
concavity of the maximizer map enters. The QLE placement and attainment
conditions ensure these are legitimate comparisons for the same F.

## RNA2. Residual lower bound and the stable integral

The lower Taylor estimate for phi gives

    H(w)>=2Bd(|w|-delta)-(B+K/2)w^2.

If |w|>=2delta the first term is at least Bd|w|. If also
|w|<=a<=Bd/[2(B+K/2)], the subtracted quadratic term is at most
(Bd/2)|w|. Hence H(w)>=(Bd/2)|w| on the indicated annulus.

The upper Taylor estimate gives
phi(c_0+w)-phi(c_0)<=|p|a+Ka^2/2<=1. Therefore

    R(w)=exp(phi(c_0)-phi(c_0+w))(exp(H(w))-1)
       >=exp(-1) H(w)>=(Bd/(2e))|w|.

Because R is nonnegative on the full receiving domain, its contribution
outside the annulus can be discarded. Integrating both signs against
lambda |w|^{-1-sigma} gives precisely

    E >=lambda Bd/e * integral_(2delta)^a w^{-sigma}dw.

The coefficient has the correct factor two. If delta=0, this lower
bound is infinite for sigma>=1 and contradicts the assumed finite E.

At sigma=1 the integral is log(a/(2delta)); solving for delta gives
RNC5. For sigma>1 it is
[(2delta)^(1-sigma)-a^(1-sigma)]/(sigma-1); reversing the negative
power correctly gives RNC6. Both right sides are at most a/2, so the
separate case delta>=a/2 is covered. At sigma<1 there is no divergent
lower bound as delta tends to zero, and the candidate claims none.

## RNA3. Exact continuation boundary

For fixed positive B,d,a and bounded E, the lemma excludes collapse
of both neighboring-center maximizers onto v_0. It is a genuine
nonlocal receiving-energy constraint, stronger than retaining only
semiconvexity or an uncontrolled classical Hessian bound.

To apply it uniformly, one still needs a usable a in terms of the test
gradient and curvature, a paid upper bound on this ACTUAL E, and a
legitimate time/spatial contact. QLE's mixed transport term and h/U
cannot be omitted when obtaining that upper bound. A local curvature
bound alone also does not replace the stated all-mark receiving-tail
convention or a separate global collision estimate. These requirements
are explicitly left conditional in RNC4. No unrestricted Holder or
transition-density conclusion follows from the audited lemma alone.

## RNA4. Final all-dimensional cone extension

The added RNC5 **PASSES**. Fix a unit direction e and compare the
maximizers at c_0 and c_0+d e. Expanding squared Euclidean norms gives

    F(v_0+w)-F(v_0)
       <=p.w+B|w|^2-2Bd[e.w-e.(v_+-v_0)].

The assumed Euclidean displacement bound implies
e.(v_+-v_0)<=delta. On e.w>=3|w|/4 and |w|>=4delta,
2Bd(e.w-delta)>=Bd|w|. The lower Taylor estimate for phi then gives
H(w)>=Bd|w|-(B+K/2)|w|^2. The opposite-center comparison gives the
same inequality on e.w<=-3|w|/4. The unchanged radius restrictions
give H>=(Bd/2)|w| and the exponential prefactor at least exp(-1).

The actual n-dimensional stable lower density is
lambda |w|^{-n-sigma}. Polar coordinates contribute r^{n-1};
multiplying by the lower residual (Bd/(2 exp(1)))r leaves r^{-sigma}.
Thus the two fixed cones give exactly

    E>=c_n lambda Bd integral_(4delta)^a r^{-sigma}dr,
    c_n=surface_measure{|theta.e|>=3/4}/(2 exp(1))>0.

This uses a positive solid angle, not a velocity-line trace. In n=1
the sphere has counting measure two, so c_1=exp(-1), consistently
with the scalar coefficient (with the weaker cutoff 4delta).

For sigma=1 the explicit consequence is
delta>=(a/4)exp[-E/(c_n lambda Bd)]. For sigma>1 it is
delta>=(1/4)[a^(1-sigma)+(sigma-1)E/(c_n lambda Bd)]^(-1/(sigma-1)).
They also hold in the trivial case delta>=a/4. These are precisely
the stated replacements in the scalar inverse bounds. Every contact,
tail, actual-row and transport/source-payment qualification is unchanged.
