# Extreme native decisions give a derivative-free signed fine face

Date: 22 November 2026. Author: /root/original_communication.
Identifier: **JFD35**.
Status: proved Gaussian observation bound for the actual capped fields.
No current estimate is inferred.

Use the JCL35 caps and signed gauge, exact
c3aaaaf860bce0fd447a14af6e8a5dca8e0a2e58. Put
g_i=exp(-beta f_i), beta=B/H, ell=exp(-B),
D=min(f_0,f_1), and E_gray=1-exp(-beta D).
The two active sets are A_i={f_i<H}. Suppose their closures have
Euclidean phase distance at least d_*>0 at the calendar slice under
consideration. Both caps may equal H outside those sets.

Choose a Borel nearest-set output classifier I(y), with arbitrary
measurable ties, and use the EXTREME Gaussian decision

    theta(y)=-B/2 if I(y)=0,  theta(y)=B/2 if I(y)=1.           (D1)

No smoothness of this trial decision is needed in the variational
formula for the observed square-root entropy.

At a color-i source, write its feature vector as (t,ell), in its
own/opposite order, where ell<=t<=1. The correct extreme decision
has exact JCL loss

    sqrt(ell)(1-sqrt(t))^2-R(1-t)
          <=-(R-sqrt(ell))(1-t).                             (D2)

Switching to the wrong extreme decision adds exactly

    (ell^(-1/2)-ell^(1/2))(t-ell)
          <=C_B:=(ell^(-1/2)-ell^(1/2))(1-ell).               (D3)

At a both-inactive source t=ell, the surcharge is ZERO, so no
classification assumption is needed there.

If the source is active and |y-z|<d_*/2, the nearest-set classifier
is correct. Test the observed variational minimum with D1 and
integrate D2--3 against the ACTUAL source and Gaussian channel.
For every finite positive prior mu of mass M,

    F_R(mu)
       <=-(R-sqrt(ell)) int E_gray dmu
              +C_B M P(|N_Gamma|>=d_*/2).                   (D4)

This is uniform over all priors, including singular ones. It uses
neither a density estimate nor classical derivative bounds.

In phase dimension n=2d,

    P(|N_Gamma|>=d_*/2)
       <=min(1, 2n exp[-d_*^2/(8n lambda_max(Gamma))]).        (D5)

This follows by a coordinate union bound and the one-dimensional
Gaussian tail. Thus the POSITIVE part of the signed JCL gauge
has a superpolynomial fine face whenever the covariance vanishes
at a power rate and the active supports are separated. The
negative gray term is retained, not discarded.

## The native separation and the future-buffer version

NCF35, exact 6e9d78fadc0ca0422e358a267e57f2a5f27a593c, proves a
uniform same-time separation for opposite active native caps:
its normalized kinetic gauge satisfies d_0^alpha>=1/2 in the
closure. Conversion from that gauge to Euclidean phase distance,
with GCP's H comparable to 1/alpha, gives

    d_*>=c exp(-C H)                                         (D6)

with structural constants. Hence D4--5 supply a native-uniform
fine estimate, not merely a fixed-classical-derivative estimate.
This uses the specific active caps of NCF; arbitrary capped pairs
do not acquire D6 from their range bounds alone.

For the single future buffer of ZBF35, exact
f406000a830a2ce23c582918ed7f6df7c1128edd, write s=exp(-beta b(t)).
Its exact shift identity gives the stronger literal bound

    Fhat_R
      <=s C_B M P(|N_Gamma|>=d_*/2)
          -s(R-sqrt(ell)) int E_gray dmu
          -R(1+ell)(1-s)M.                                  (D7)

For the terminal band buffered by b(t)>=b_*>0, this is strictly
negative once the Gaussian tail is less than half the last
coefficient. For large H with beta=B/H and fixed b_*, a sufficient
condition has the form

    lambda_max(Gamma)<=c d_*^2/[1+log H].                     (D8)

Constants depend on the fixed B,R,b_*,dimension. With the natural
kinetic covariance, this gives a negative diagonal strip of age
at least c exp(-C H)/(1+log H)^(sigma/2), after adjusting the
structural exponential constant. The bound is independent of
the classical approximation's gradient size.

D7 therefore sharpens ZBF's all-prior negative-face construction
and its legal terminal-integrated objective. It does not turn an
unshifted current bound into a shifted one, bound NCA's decision
conflict, or establish a propagation inequality at a first zero.
Those remain separate obligations.

This source was preserved through the GitHub blob API during the
observed execution-environment outage. No local write or ref update
is claimed.
