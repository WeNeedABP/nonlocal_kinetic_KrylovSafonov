# Independent audit of the mass-momentum Hilbert correction

Date: 2026-10-25. Reviewer: `/root/phase_selection/audit_pas`.

## Frozen versions, provenance, and verdict

CANDIDATE_VERSION: initial complete source
`mass_momentum_hilbert_correction_20261025c.md`, Git blob
`39b9c65a0244d4dd63c16624f708b6579eec8eb9`. The author subsequently clarified
the opening hypotheses, yielding revised blob
`8187c23ef4ac8172e937399d5db2554819ee80b0`; the narrow recheck below applies
to that version. Both hashes were obtained directly from the local bytes.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: separate LLM worker from the author,
assigned by `/root` to reconstruct the result, with no inherited review
verdict. Read the complete initial source. Previously read the exact target
and research procedure, and independently reviewed the HSR sign example and
MHP definitions. Those earlier reviews supply context, not a substitute for
the explicit calculations here. No new subagent was spawned, and no
numerical or formal proof certification is claimed. No source or shared
checkpoint file was edited by this reviewer.

SCOPE_CHECKED_AND_NOT_CHECKED: MMP1--MMP4 in the smooth positive periodic
forward-law setting; mass-coordinate moment equations, spatial convolution,
the lower-density-independent endpoint, the exact Hilbert derivative and
commutator, and the Gaussian mean-test scaling. No rough-law transport
estimate, variable-spread correction, uniform density estimate, or target
Holder conclusion is certified.

VERDICT: **NO_GAP_FOUND** for the revised explicitly stated auxiliary scope.

ISSUES AND REPAIRS: the initial opening did not expressly identify f as a
forward law of the Markov generator, or list the uniform quadratic-variation
rate used later for a smoothing-uniform moment bound. These are genuine
scope distinctions: state-dependent increment-even generators do not
generally conserve the integral of a function evolving under their backward
operator, and bounded jump sizes alone do not bound jump intensity or the
quadratic-variation rate. The calculations were valid under the intended
forward-law and rate assumptions, but their interpretation needed to be
explicit. The author added both assumptions in revised blob
`8187c23ef4ac8172e937399d5db2554819ee80b0`; direct inspection confirms that
this resolves both issues. No algebraic repair was needed.

## 1. Forward moment equations and periodic mass coordinates

For the forward law, testing the velocity generator against 1 and v gives
zero collision contributions. This uses generator-law duality and the
no-drift martingale property, not pair symmetry of its state-dependent
jump kernel. The uniform quadratic-variation bound supplies the needed
moment control for truncating the unbounded linear test. Consequently

    m_t+j_x=0,
    j_t+(e_2)_x=0,
    e_2=m(b^2+S), j=mb.

Spatial convolution preserves these two linear conservation equations.
If the convolved fields define their own m,b,S, the identity
e_2=m(b^2+S) remains exact; it is not the convolution of the original
nonlinear variance term alone.

On the circle, choose a moving mass-coordinate lift X with
X_a=1/m and X_tau=b. Such a coordinate is consistent because the
continuity equation is precisely its compatibility condition. The lift
satisfies X(a+M)=X(a)+L. Write q=X_a. Commuting derivatives gives
q_tau=b_a. Dividing the momentum equation by m and subtracting the
continuity contribution yields

    b_t+b b_x=-(1/m)(mS)_x.

Since partial_a=(1/m)partial_x along X, the material derivative is

    b_tau=-partial_a(mS)=-partial_a(S/q).

These equations include the full evolution of the pressure through S;
they do not assert any closed equation for S or any absence of its
collision source. Only the instantaneous mass and momentum collision
contributions vanish.

## 2. Endpoint: no lower bound for m enters the constant

In mass coordinates,

    integral q da=L,
    integral b^2 da=integral m b^2 dx
                   <= integral integral v^2 f dv dx.

The elementary estimate can even be taken with constant one:

    log(1+r)=integral_0^r ds/(1+s)
              <=integral_0^r ds/(2sqrt(s))=sqrt(r),

using 1+s>=2sqrt(s). Thus chi(q)=log(1+q) is in L2(da) and
||chi(q)||_2^2<=L whenever q is integrable. The periodic Hilbert
transform is an L2 contraction, including its zero action on constants.
Cauchy--Schwarz gives

    |<b,H chi(q)>| <= sqrt(L) ||b||_2
                    <= [L integral integral v^2 f dv dx]^(1/2).

This proves MMP2.2 without any lower-density parameter, mass-coordinate
derivative norm, or entropy bound. The circle length L is a stated
geometric factor, not a hidden structural constant.

Under the revised assumption that the predictable velocity
quadratic-variation rate is uniformly bounded by C_Q, martingale
localization and the square identity give a total second-moment bound
by its initial value plus C_Q times elapsed time, with the appropriate
total-mass factor when f is not probability-normalized. Spatial
convolution preserves the total second moment and total mass. Hence
the asserted smoothing-uniform endpoint follows under exactly these
assumptions. A finite jump radius by itself would not imply this bound.

## 3. Exact derivative and commutator sign

For smooth positive data set p=S/q and c=chi'(q)=1/(1+q). Differentiate
J=<b,H chi(q)> and substitute the two moment equations:

    J_tau=<-p_a,H chi(q)>+<b,H(c b_a)>
          =<p,|D_a|chi(q)>+<b,H(c b_a)>.

The first integration by parts has a plus sign because
partial_a H=H partial_a=|D_a|. At constant q=q0 the first term vanishes
even if p varies, since |D_a| annihilates the constant chi(q0); the
second term is exactly

    (1/(1+q0))<b,|D_a|b>.

For variable c, use

    H(c b_a)=|D_a|(c b)-H(c_a b).

Let A=<b,H(c_a b)>. Skew-adjointness gives
<b,c_a H b>=-A, and consequently

    <b,[c_a,H]b>=-2A.

Substitution proves precisely the plus-one-half commutator sign in
MMP3.3. Neither <b,|D_a|(c b)> nor the commutator can be discarded merely
because c is positive. The pressure term is also unsigned for general
variable S. The source correctly retains both. Collision freedom here
means freedom of J's instantaneous collision derivative at fixed spatial
state; it does not mean that its full time derivative is independent of
the pressure produced by earlier collisions.

## 4. Gaussian mean test and its nonuniform coefficient

This comparison uses the HSR range 1<sigma<2 and S>0. Write
alpha=sigma-2 in (-1,0), and let Z_1 be Gaussian with variance 2. Then

    G(z)=S^(alpha/2)G_1(z/sqrt(S)),
    G_1(y)=(sigma-1)E|y+Z_1|^alpha.

The function G_1 is even, smooth, and has bounded second derivative.
For an explicit bound, move the derivatives onto the Gaussian density
g and split its convolution with |u|^alpha at |u|=1. The local part is
bounded by ||g''||_infinity integral_(|u|<=1)|u|^alpha du, and the
remaining part by ||g''||_1 because |u|^alpha<=1 there. This avoids
illegitimately differentiating the singular power twice.

Evenness gives G_1'(0)=0; Taylor's integral formula therefore gives

    |G(0)-G(z)|<=C_sigma S^((sigma-4)/2)z^2.

Nonnegativity follows from the strictly decreasing positive-half-line
Gaussian convolution already reconstructed in HSR. Thus MMP4.1 holds
globally in z, with the stated power of S.

With the periodic kernel W from HSR,

    integral integral W(a-c)(b(a)-b(c))^2 da dc
        =2<b,|D_a|b>.

Multiplication by m0 S yields the bound
C_sigma m0 S^((sigma-2)/2)<b,|D_a|b>, as in MMP4.2; the harmless factor
2 is absorbed into C_sigma. Comparing with the coefficient
1/(1+q0) in J_tau gives the required correcting multiple proportional
to

    m0(1+q0)S^((sigma-2)/2)=(m0+1)S^((sigma-2)/2).

This is valid for the indicated constant-mass Gaussian family. It is
not uniform as S decreases to zero, and it also does not independently
bound the coefficient over arbitrarily large m0. Both limitations are
visible in the exact displayed coefficient. At fixed m0 and a positive
lower bound on S, a fixed sufficiently large multiple of -J controls
that specific positive HSR production. There is no inference that it
controls arbitrary posterior fields or pays the variable-q defects.

## 5. Narrow recheck and permitted conclusion

The opening repair explicitly calls f a forward-law/adjoint density,
distinguishes it from the target's backward solution, and assumes a
uniform predictable quadratic-variation rate. It changes none of the
verified identities. The revised source therefore has the stated
NO_GAP_FOUND verdict in its smooth periodic auxiliary setting.

The resulting advance is a bounded mass-momentum functional with a
computable collision-free instantaneous derivative and the favorable
constant-mass mean term. The pressure pairing, variable-density
commutator, low-dispersion coefficient, and any derivatives induced by
a variable spread weight remain unpaid. No uniform transport closure,
projected density conclusion, or original-target resolution is supplied
by this audit.
