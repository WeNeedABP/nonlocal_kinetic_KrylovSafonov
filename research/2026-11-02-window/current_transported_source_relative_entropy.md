# The actual source has a logarithmic cost under a transported observation

Date: 2026-11-02. Author: /root/signed_current. Status: complete
common-channel/source estimate; independent audit requested.
The parallel commuting-window note is owned by /root/direct_contact.
This estimate supplies its positive birth term. It does not replace
TSE's ordered exact-base source estimate by a diagonal version.

## SKL1. One transported product kernel

In position and velocity dimension d, take the normalized rational
densities

 q_S(x)=c_x S^(-d)(1+|x|^2/S^2)^(-p_x),
 p_R(v)=c_v R^(-d)(1+|v|^2/R^2)^(-p_v),

where p_x,p_v>d/2 and S,R>0. Larger exponents may be used when another
part of the argument needs noise moments. For real a set

        K_a(x,v)=q_S(x-a v)p_R(v).                  (SKL1)

Equivalently add independent rational noises xi,zeta by
(X,V)->(X+xi+a zeta,V+zeta). The linear change of coordinates has
determinant one. At physical time s the choice a=s-t, for fixed
terminal t, commutes exactly with free kinetic transport. No current
calculation is needed for the source inequality below.

Let mu be any finite nonzero physical phase measure of mass M, and
let Gamma be the actual compact probability mark law with |w|<=R0.
Write

 m=K_a*mu,
 S=lambda K_a*integral (T_w)_#mu Gamma(dw),
 T_w(X,V)=(X,V+w).                                 (SKL2)

This is the genuine whole A receiving source of ASP, observed by the
same kernel as the old population. Its mass is lambda M. A selected
subsource is allowed by domination 0<=S_selected<=S; its own recent
population may be used in the nonnegative test below.

## SKL2. Translation entropy of the observation kernel

For the rational density k_r(z)=c r^(-d)(1+|z|^2/r^2)^(-p),

 D((T_b)_#k_r || k_r)<=2p log(1+|b|/r).             (SKL3)

Indeed the triangle inequality in one higher dimension gives

 1+|z+b|^2/r^2 <=(1+|b|/r)^2(1+|z|^2/r^2).

Insert this inequality in the explicit log density ratio and integrate
against k_r. The logarithmic tails are integrable for p>d/2. The
bound is zero at b=0, as it should be.

A physical velocity mark w shifts the independent coordinates of
SKL1 by (-a w,w). Thus additivity of relative entropy for product
densities gives

 D((T_w)_#K_a || K_a)
   <=2p_v log(1+|w|/R)+2p_x log(1+|a||w|/S).       (SKL4)

Both observations retain the same latent physical point and mark.
Form a reference joint measure with latent law (mu/M)Gamma(dw) and
old observation kernel centered at that point; form the second joint
measure with the same latent law and the observation centered after
the actual mark. Their relative entropy is the Gamma average of
SKL4. Marginalizing the latent variables is a common probability
channel. The elementary log-sum inequality therefore proves

 D(S/(lambda M) || m/M)
   <=2p_v integral log(1+|w|/R)Gamma(dw)
         +2p_x integral log(1+|a||w|/S)Gamma(dw)
   <=2p_v log(1+R0/R)+2p_x log(1+|a|R0/S).         (SKL5)

There is no replacement of a future physical path in this coupling.
It couples ONLY the simultaneous old/source observation at its real
birth point. Arbitrary dependence of the later physical row is retained.
No regularity or absolute continuity of mu is assumed.

## SKL3. Positive logarithmic birth forcing

Let n be any nonnegative observed recent population with finite mass N,
and put r=n/m. The positive kernel makes m positive everywhere. Then

 integral S log(1+r)
  <=lambda M {D(S/(lambda M)||m/M)+log(1+N/M)}.     (SKL6)

To check this without prior integrability assumptions, let P=S/(lambda M),
Q=m/M and f=1+r. Nonnegativity of relative entropy against the tilted
probability fQ/(integral f dQ) gives

       integral log(f)dP<=D(P||Q)+log integral f dQ.

Apply this first to bounded truncations of f, then use monotone
convergence. The last integral is 1+N/M, proving SKL6. In particular
SKL5 makes the original nonnegative birth test integrable. For a
selected subsource, its same test is no larger than SKL6 for the
whole S; this does not require its selected incoming law to equal mu.

For ASP, M=1 and N<=lambda. Thus the full actual birth cost is

 integral S log(1+r)
  <=lambda[2p_v log(1+R0/R)
           +2p_x log(1+|a|R0/S)+log(1+lambda)].    (SKL7)

This improves a polynomial shift-moderation bound to a logarithmic
one. It is an upper estimate for the positive birth term, not a bound
for the complete signed state current. The latter has its separate
even-row calculation.

## SKL4. Exponential window averaging does not cost its full length

Fix terminal t and use a=s-t=-l on a past window 0<l<ell. For the
exponential recent population of age h, choose S=hR. Average SKL7
with its actual death integrating factor h^(-1)exp(-l/h). Since

 log(1+(l/h)R0/R)
                  <=log(1+R0/R)+log(1+l/h),
 integral_0^infinity exp(-u)log(1+u)du<=1,

one obtains, uniformly in ell>0,

 (1/h)integral_0^ell exp(-l/h)
        [integral S_(t-l) log(1+r_(t-l))]dl
       <=C_(lambda,p_x,p_v,R0)[1+log(1+1/R)].       (SKL8)

No condition S>=ell R was imposed. The exponentially weighted source
cost sees ages of order h, even if a longer window is used to damp its
initial entropy face. This is why a fixed-window maximum of the shear
factor can give a spurious loss.

Combining SKL8 with the separately proved signed state bound
C_lambda,Lambda [R^(-1)+l/S]^sigma and the exact commuting-window
entropy balance gives a prospective terminal estimate of the form

 F_terminal <= exp(-ell/h)F_initial
                     +C[1+log(1+1/R)+h R^(-sigma)]. (SKL9)

The state proof and precise balance, including all time faces, belong
to the parallel window note. SKL9 is recorded here as that implication,
not as a substitute for those checks. ASP's genuine count entropy
bound pays F_initial by C[1+log(1/h)] at fixed h. For example taking
ell/h=2log log(1/h) for sufficiently small h damps that face, while
the source term in SKL8 remains unchanged.

## SKL5. The limit that remains unpaid

For both velocity and base observation tending to zero together,
the observed old and recent measures converge narrowly to the old
phase measure and the true postbirth source, respectively. The
transverse source has a singular part relative to the old phase law
on E, so lower semicontinuity forces their relative entropy to
diverge. This observation does NOT require fixed-h-first visibility.

However SKL8--9 still grow like log(1/R). Hence they do not contradict
that divergence. At fixed R, the old velocity-observed source is
absolutely continuous with respect to the old velocity-observed
measure, and simultaneous base blur S=hR is not the exact-base limit
used by WSA/TSE. TSE's estimate at that exact base cannot be inserted
at S=hR without a further proof about the actual source population.

Thus there is a genuine logarithmic birth cost left after the improved
signed state estimate. The outstanding task is a source-sensitive
cancellation or stronger bound for that term, or a quantitatively
stronger entropy lower bound at this observation scale. Merely
asserting a fixed-R scale conflict or qualitative phase singularity
does not settle that comparison.
