# A future height buffer gives zero adverse source and a strict negative fine face

Date: 22 November 2026. Author: /root/original_communication.
Identifier: **ZBF35**.
Status: proved source and observation reduction, including an actual
self-consistent law for arbitrary finite terminal weights. Independent
audit requested. No optimized-current inequality is asserted.

## 1. Antecedents and one fixed history

The complete JCL35 source
c3aaaaf860bce0fd447a14af6e8a5dca8e0a2e58, SLO35 source
4ffe43a1adbaaf37816e643bd8aa0240c35c258b, HAC35 source
b741aea3bfc75136751afb155084fad8094ce21b, and TIO35 source
f269ba706538d70ac8b82d8e8c0c38bb3069a061 were read.
TIO's later SLO-citation clarification does not change its formulas.

Adding a future time buffer to an upper-source height is elementary.
The interface recorded here is its combination with the FIXED gray
constant of JCL. It makes the signed fine face uniformly negative
over ALL competing priors, so a genuine one-sided positive-part
objective has no singular diagonal at a fixed classical stage.

Fix 0<T_0<T_1<S, and one classical DCC capped pair on [0,S].
Let C(t)>=0 be a bounded continuous time-only upper source, and let
eta>0. Keep the original finite controlled annulus and reference row
of SLO. The actual feasible rows are precisely those satisfying

    (Y+L_q)f_i+delta J_i<=C(t)+eta,  i=0,1,                   (Z1)

with the full constant stable background and every true receiver.
The reference row has the stronger bound C(t), giving Slater slack.
Also 0<=f_i<=H and max(f_0,f_1)=H.

The strip [0,S], the terminal band [T_0,T_1], and all observation and
terminal weights below are fixed BEFORE the law is constructed.
No terminal-specific replacement of the law is used.

## 2. Exact source removal with a strict favorable reserve

Define one common future buffer

    b(t)=int_t^S [C(s)+2eta]ds,
    fhat_i(t,z)=f_i(t,z)+b(t).                               (Z2)

Then b>=0, every height remains globally nonnegative, and every
feasible actual row in Z1 satisfies

    (Y+L_q)fhat_i+delta J_i<=-eta.                            (Z3)

The reference row has right side at most -2eta. Pair increments,
J_i and all true velocity receiving differences are unchanged.
Thus the feasible set has not been altered: applying SLO to the
ORIGINAL caps with allowance C+eta gives exactly the rows needed
in Z3. No extension of SLO's constant-plateau formulation is required.

Fix beta=B/H and ell=exp(-B), with B>0 fixed. Put

    g_i=exp(-beta f_i),  s(t)=exp(-beta b(t)),
    ghat_i=s(t)g_i.                                          (Z4)

The observed color ratio and its optimal Gaussian decision theta
are unchanged by this common positive factor.

Use the JCL loss with its constant kept at the TERMINAL ORIGINAL
value 1+ell:

    Lhat_R(h,theta)
       =exp(theta-beta h_0)+exp(-theta-beta h_1)
           -2exp[-beta(h_0+h_1)/2]
           +R[exp(-beta h_0)+exp(-beta h_1)-1-ell].           (Z5)

This constant is not replaced by 1+exp[-beta(H+b(t))].
Take R>=1+exp(B/2).

Although fhat has a moving plateau H+b(t), its height differences
still obey |fhat_0-fhat_1|<=H. The strip
{h_i>=0, |h_0-h_1|<=H} is convex. JCL's Hessian and monotonicity
proof uses only the ratio of exp(-beta h_i), hence is valid on this
whole strip with the SAME R. The decision satisfies |theta|<=B/2.

Let bhat_i be the actual averaged height derivative of Z5.
It is nonpositive. Its exact sum is

    -sum_i bhat_i
       =beta[C_z(fhat(z))+R(1+ell)].                          (Z6)

Consequently Z3 supplies a NONNEGATIVE source contribution, retaining
the paired curvature reserve, of at least

    eta beta [Fhat_R+R(1+ell)M].                              (Z7)

Here M is the base mass. The bracket is nonnegative before source
averaging, just as in JCL. There is no adverse scalar source
(C/H)dt left. No derivative of a moving gray constant occurs,
because the constant in Z5 was fixed.

This statement pays only the actual height-source part of the
complete chain. It does not estimate the remaining physical current,
observer copy or a separate history commutator.

## 3. Exact relation to the unshifted functional and raw objective

At a common Gaussian observation K define

    N=2 int sqrt(K(g_0 mu)K(g_1 mu)),
    U=2 int sqrt(g_0g_1)dmu,
    F_R=N-U+R int(g_0+g_1-1-ell)dmu.

The shifted signed gauge is exactly

    Fhat_R=s(t)[F_R+R(1+ell)M]-R(1+ell)M.                    (Z8)

Its prior first-variation source test therefore satisfies

    Psihat=s Psi-R(1+ell)(1-s),
    Ahat=delta_w^2 Psihat=s A.                               (Z9)

The raw row objective has only been multiplied by s(t)>0 at an
individual terminal parameter. All material and source terms in
the time derivative must still use the shifted fields.

If F_R(0,T)>=z_*>0 uniformly on the chosen terminal band, then

    Fhat_R(0,T)>=s(0)z_*-R(1+ell)(1-s(0))M.                  (Z10)

For a structural finite b(0), fixed B,R, and H tending to infinity,
this is at least z_*/2 for sufficiently large H. The initial own
height increased by b(0), a bounded unscaled amount; its scaled
gray penalty is O(b(0)/H). No condition making that unscaled
increase zero is needed.

## 4. A uniform Gaussian Jensen bound for every prior

Let

    theta_f(t,z)=(1/2)log[g_1(t,z)/g_0(t,z)].

At this fixed classical stage it is globally Lipschitz in phase,
uniformly in t<=T_1, with a finite constant L_stage, and its values
lie in [-B/2,B/2]. The common buffer does not change it.

In the observed variational formula for N, use the trial output
decision theta_f(t,y). It is legitimate for ANY input probability
mu, with no density or support assumption. Subtracting the exact
source minimum U gives

    0<=N-U
       <=int mu(dz)K(y-z) 2sqrt(g_0g_1)(z)
              [cosh(theta_f(y)-theta_f(z))-1]dy
       <=C_B L_stage^2 Tr(Gamma) M.                          (Z11)

The last bound uses the bounded decision difference, its global
Lipschitz constant and the Gaussian second moment. It is uniform
over ALL competing priors. There is no refitted conditional law.

Since g_0+g_1<=1+ell pointwise, Z8 gives

    Fhat_R(t,T;mu)
       <=C_stage Tr Gamma(t,T) M
                   -R(1+ell)[1-exp(-beta b(t))]M.            (Z12)

Take M=1 for the optimizer construction. For t<=T_1,

    b(t)>=b_*:=2eta(S-T_1)>0.                               (Z13)

Suppose the fixed kinetic observer family is continuous away from
T=t, positive definite on closed positive-age bands, and satisfies

    sup_(T in [T_0,T_1], 0<T-t<=epsilon)
                   Tr Gamma(t,T) ->0 as epsilon->0.          (Z14)

The usual deterministic kinetic covariance has this property.
Then there are positive constants epsilon_* and c_* at this fixed
stage and H such that

    Fhat_R(t,T;mu)<=-c_*<0
       whenever 0<T-t<epsilon_*,                            (Z15)

uniformly over t,T in the indicated band and over EVERY prior mu.
For example take c_* half of
R(1+ell)[1-exp(-beta b_*)], and choose epsilon_* using Z12.

The width epsilon_* may depend strongly on H and the classical
stage. No structural lower bound for it is asserted. Its uniformity
over competing priors, rather than its size, is the point needed
in the next section.

## 5. Arbitrary finite terminal weights now give a legal objective

Fix a smooth nonnegative h_delta such that

    h_delta(r)=0 for r<=0,
    0<=chi_delta(r):=h_delta'(r)<=1,
    chi_delta(r)=0 for r<=0.                                 (Z16)

One may use a smooth one-sided approximation of the positive part.
A logistic or a symmetric smoothing with nonzero negative-side
derivative does NOT have the property required here.

Let Lambda be ANY fixed finite positive Borel measure on [T_0,T_1],
including a measure with atoms. Let gamma>=0 be any finite number.
For t<T define the prior first-variation raw objective

    Abar(t,z,w;mu)
       =int_(T>t) (T-t)^(-gamma)
           chi_delta(Fhat_R(t,T;mu)) Ahat(t,T,z,w;mu)
                                                        Lambda(dT). (Z17)

By Z15--16 the integrand is IDENTICALLY zero for
0<T-t<epsilon_*. It can therefore be defined as zero for T<=t
as well. Its apparent singularity never contributes, uniformly
over all priors.

The total JCL Euler tests are bounded on the fixed posterior-ratio
band. Hence |Ahat|<=C_B,R uniformly, even as Gamma collapses.
The bound

    |Abar|<=C_B,R epsilon_*^(-gamma)Lambda([T_0,T_1])           (Z18)

follows. Away from the discarded diagonal, joint weak continuity
in the prior and local source/mark continuity are exactly the
positive-band argument of SLO/TIO. The zero diagonal strip makes
their extension continuous on the whole closed calendar strip.
Dominated convergence against a finite terminal measure proves
the same assertion when Lambda has atoms.

Thus Abar is bounded, jointly continuous and even in w. It is the
literal first variation of the fixed positive-part terminal
functional, followed by a source mark translation; there is no
extra derivative of chi_delta in this raw objective.

Apply SLO to Abar with the ORIGINAL caps and the feasible set Z1.
One obtains ONE actual conservative original-calendar Markov law
whose annular row maximizes Z17 subject to both height inequalities.
On this same law the shifted heights have the exact favorable
source Z3. Full stable tails and all terminal receiving values
are retained.

This extends the objective-construction part of TIO beyond gamma<1
and beyond absolutely continuous terminal measures, for THIS
buffered signed gauge at a fixed stage. It does not pass delta to
zero or claim a structural bound for the optimizer as epsilon_*
shrinks with the native parameters.

## 6. The remaining current gate has not disappeared

The reduction gives a positive coarse entrance, zero adverse scalar
height source, and a strictly negative fine face. A complete
propagation inequality must still be proved for the SHIFTED gauge.

For example, if on one actual law one proved, whenever Fhat_T>0,

    dFhat_T/dt >=-k_T(t)Fhat_T,

with k_T locally integrable on every [0,t_*] with t_*<T, the positive
part could not reach zero at any such finite time. Gronwall would
contradict Z15. No threshold gamma<1 is needed for this
SOURCE-FREE positive-region statement. The analogous terminal-
integrated assertion must retain its actual complete current.

But an old relative estimate for F_R does not transform for free.
Indeed (Z8) implies

    s F_R=Fhat_R+R(1+ell)(1-s)M.

Therefore an old loss -gamma F_R/(T-t) becomes, after multiplication
by s, an additional loss

    -gamma R(1+ell)(1-s)M/(T-t)

besides the desired shifted relative loss. Neither the future buffer
nor Z15 has paid that term. The same caution applies to any
remaining history measure or coefficient/observer commutator.
The unresolved JCL/NCA optimized-current inequality is still
load-bearing.

This note establishes the source/fine-face/one-history reduction,
not an unrestricted Holder proof or a counterexample.

It was preserved directly through the GitHub blob API during the
observed execution-environment outage. No local write or branch
update is claimed.
