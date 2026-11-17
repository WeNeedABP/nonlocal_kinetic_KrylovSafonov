# Current finite regression and the native common-moment transport commutator

Date: 2026-11-17 UTC. Author: `/root/native_information`.
Identifier: **NRT26**, version 2.
Status: complete exact reduction and scoped calibration; independent audit
requested. The actual full-row transport gate remains OPEN.

This connects RGR26's paid collision estimate to the native spatial
classifier and the ordinary relative moment equations. All coefficients
below are CURRENT regression coefficients under the SAME ordinary law.
The leading transport is a common-moment convolution commutator. Native
label/field errors are paid at a positive power for a fixed observation
width. The relative HWT equations do not themselves bound that commutator.

## 1. Unchanged law and exact ridge moment matrices

Use RGR26's ordinary actual natural law mu_t, bounded harmonic U,
fixed bounded smooth feature beta in R^k, fixed ridge theta>0, and
raw spatial observation kernel K_epsilon. Let

    xi(v)=(1,beta(v)) in R^(k+1),
    D=diag(0,Id_k),       e_0=(1,0,...,0).

For each t define the following raw x measures and their convolutions:

    rho(dx)=int mu(dx,dv),
    r(dx)=int xi(v)mu(dx,dv),
    s_l(dx)=int V_l xi(v)mu(dx,dv),

    m=K_epsilon*rho,
    M=K_epsilon*(int xi xi^T mu)+theta m D,
    J_l=K_epsilon*(int V_l xi xi^T mu)
                         +theta [K_epsilon*(int V_l mu)]D,
    c=K_epsilon*(int U xi mu),
    q_l=K_epsilon*(int U V_l xi mu).                    (NRT1)

Matrix and vector products below are in feature space. The actual
ridge optimizer z=(a,b) satisfies

    M z=c,       F(y,v)=z(y) dot xi(v).                 (NRT2)

The penalty is weighted by the actual output m, exactly as in RGR.
Since beta is bounded and theta>0,

    c_(theta,beta) m Id <=M<=C_(theta,beta)m Id,
    |z|<=C_(theta,beta),
    |grad_y z|<=C_(theta,beta)epsilon^(-1).             (NRT3)

The last inequality differentiates only the positive Student kernel.
No conditional velocity Gram lower bound or individual row derivative
is used. Also M e_0=K*r and J_l e_0=K*s_l; the ridge term vanishes
on e_0.

The COMPLETE reverse transport term of RGR8 is exactly

    T_theta=2 sum_l int (partial_l z)^T(q_l-J_l z)dy.   (NRT4)

Indeed the first part of J_l gives the residual squared-loss current,
and the additional theta term gives precisely the negative derivative
of the current ridge penalty. Dropping that term would change NRT4.

## 2. Separate only the paid native error

Let vartheta(t,x) in [0,1] be the SAME native spatial classifier,
using NLA5's positive smooth mollification when derivatives are
needed and including its uniform approximation error in delta.
The raw eta-average of clip W_j is only Lipschitz at fixed j; no
a.e. derivative of that raw function is evaluated on a possibly
singular parent. Assume the actual ordinary budgets on the physical strip are

    int E_mu[|U-I|+|I-vartheta(t,X)|]dt<=C delta,
    sup_t E_mu |V|^q<=C_q,      some q>1.              (NRT5)

These are NLA's actual field/classifier fidelities and the endpoint-
ground moment. For example one may use any fixed 1<q<d+sigma.
No product receiving measure is substituted for mu.

Define the literal spatial convolution commutators

    C_0(y)=K*(vartheta r)(y)-vartheta(t,y)(K*r)(y),
    C_l(y)=K*(vartheta s_l)(y)-vartheta(t,y)(K*s_l)(y),

    d_0=K*(int [U-vartheta(t,x)]xi(v)mu(dx,dv)),
    d_l=K*(int [U-vartheta(t,x)]V_l xi(v)mu(dx,dv)).
                                                               (NRT6)

At a fixed classical stage vartheta is defined and smooth everywhere
needed. Its derivatives are NOT estimated or differentiated in NRT6.
The identities M e_0=K*r and J_l e_0=K*s_l give EXACTLY

    c=vartheta(t,y) M e_0+C_0+d_0,
    q_l=vartheta(t,y)J_l e_0+C_l+d_l,

    q_l-J_l z
       =K_l+d_l-J_l M^(-1)d_0,
    K_l=C_l-J_l M^(-1)C_0.                            (NRT7)

Thus the common-moment transport gate is

    T_theta
       =2 sum_l int (partial_l z)^T K_l dy
                       +Err_native.                  (NRT8)

This retains the CURRENT z and M, not the optimizer of an artificially
productized or refitted law.

## 3. Complete error bound, including the conditional product

Put eta_y=E[|U-vartheta(t,X)| | Y=y]. It lies in [0,1].
By boundedness of xi,

    |d_0|<=C m eta_y,
    |J_l|<=C m E_y|V|,
    |J_l M^(-1)d_0|<=C m E_y|V| eta_y.                (NRT9)

The last expression is a product of conditional expectations, not
the conditional expectation of a product. It is still paid: Holder
and conditional Jensen give, with q'=q/(q-1),

    int dt int m E_y|V| eta_y dy
       <= [int dt E|V|^q]^(1/q)
                       [int dt int m eta_y^(q')dy]^(1/q')
       <=C delta^(1-1/q).                             (NRT10)

The same Holder estimate directly pays int|d_l|. Combining NRT3,
NRT8 and NRT10 yields the exact scoped conclusion

    |int Err_native dt|
       <=C_(theta,beta,q) epsilon^(-1)delta^(1-1/q).   (NRT11)

All original birth fibers may be retained and integrated with their
unchanged finite marginal, provided the displayed uniform moments
hold. There is no cancellation of the leading K_l in this estimate.
A polynomial observation schedule may pay NRT11, but then the
COMMON commutator in NRT8 must still be treated.

## 4. What the ordinary HWT/moment balance supplies

For any fixed bounded C_b^2 velocity test phi with full natural
|L_Q phi| bounded, define the SAME actual relative moments

    R_phi=int (I-vartheta)phi mu,
    Z_phi=int V (I-vartheta)phi mu,
    E_phi=int (I-vartheta)L_Q phi mu,

    r_phi=int phi mu,       s_phi=int V phi mu.

The uncolored and immutable-colored forward equations imply, in
distributions,

    r_phi partial_t vartheta+s_phi dot grad_x vartheta
       =E_phi-partial_t R_phi-div_x Z_phi.             (NRT12)

The equation is exact before estimating any term. With compact
physical-time support after the original births, NRT5 gives

    ||R_phi||_TV+||E_phi||_TV<=C_phi delta,
    ||Z_phi||_TV<=C_phi delta^(1-1/q).                 (NRT13)

For noncompact time tests keep the exact endpoint term in R_phi;
birth-time mixtures likewise retain their true boundary injections.
The tests xi_j and xi_j xi_h are legitimate: the finite feature
family is fixed, and the complete natural generators are bounded
with all receiving tails and the canonical ground drift retained.

This is the ordinary-population version of the finite-stencil
relative balance in FVS. It bounds the left side of NRT12 as a
signed distribution against controlled smooth tests. It does NOT
replace K*(vartheta r) by vartheta K*r, and it does not estimate
K_l after multiplication by the current derivative partial_l z.
That additional commutator estimate is the exact remaining gate.

Using HCP's raw narrow components instead of I changes the same
values by a native error. Their stopped drifts and mixed brackets
with fixed finite velocity features are paid by the actual native
budgets. But integration by parts against the entire current
regression loss reproduces its full risk derivative and physical
collision term together. One cannot declare the risk derivative
small merely because the raw-minus-bit VALUE is small. Such a
substitution supplies no independent estimate of NRT8.

## 5. A calibration of the relative-balance implication only

The following example is NOT an admissible full-row native law.
It tests the assertion that the small relative moment equations
NRT12--13 alone bound T_theta by a uniform linear risk clock.

In d=1 use the Cauchy spatial kernel
K_epsilon(x)=epsilon/[pi(epsilon^2+x^2)]. On 0<=t<=epsilon let

    mu_t=(1/2)delta_(X=epsilon+t,V=1)
                    +(1/2)delta_(X=-epsilon-t,V=-1),
    I=(1+V)/2.                                        (NRT14)

This is free ballistic transport, with NO collision generator.
Choose a fixed smooth bounded odd beta with beta(1)=b_0>0 and
beta(-1)=-b_0. Choose a smooth spatial vartheta_epsilon which is
zero on x<=-epsilon/2 and one on x>=epsilon/2. Then I equals
vartheta_epsilon(X_t) exactly, and T_v vartheta_epsilon vanishes
on both paths. Every relative moment in NRT12 is identically zero,
for every velocity test, not just the finite regression features.
All velocity moments are bounded by one.

Let p=P(I=1 | Y=y), r=p(1-p). Conditional on Y, beta=b_0(2I-1),
so the exact ridge Bayes risk is

    R_theta(I)=int m h(p)dy,
    h(p)=theta p(1-p)/[theta+4b_0^2 p(1-p)].          (NRT15)

After y is rescaled by epsilon, this equals a smooth function
F(A) of A=(epsilon+t)/epsilon. The function h is strictly concave:
writing r=p(1-p), h_r=theta^2/(theta+4b_0^2r)^2>0
and h_rr<0, so h''=h_rr(1-2p)^2-2h_r<0.

Moreover F(2)<F(1). Here is an exact channel proof. Scale the
observation with separation 2 by one half and add an independent
Cauchy noise of scale 1/2. The Cauchy convolution identity
K_a*K_b=K_(a+b) gives the separation-1 observation. Its extra
noise has positive density everywhere, so its conditional
posterior mixes a nonconstant separation-2 posterior. Strict
Jensen for h gives the strict inequality. All relevant densities
are smooth and positive, so this also agrees with the ordinary
differential current.

Since there is no collision in NRT14, the exact regression ledger
there gives

    int_0^epsilon T_theta dt=F(1)-F(2)>0,
    int_0^epsilon R_theta dt<=C epsilon.              (NRT16)

Thus no uniform T_theta<=C R_theta conclusion follows from those
relative balances and moment bounds alone. The example does NOT
satisfy the full stable lower row, NLA's genuine product birth
provenance or its fixed positive reward gap. It is not a target
counterexample and does not refute a proof using those additional
actual-law restrictions. It isolates exactly what cannot be read
out of the relative equations without a new input.

## 6. Sources and continuation point

- RGR26 v1, 46e047b40da47b982f42af832f53b7aa57bff0ad, was read in
  full. NRT1--4 are its same ordinary potential and exact ridge
  transport, expressed in complete feature-moment matrices.
- NLA v2, a0b78dd9cf86ae5c47327a3028c7754b878fd8e9, supplies the
  actual law, native spatial classifier, harmonic field and moments.
- FVS26 v2, 32996e76b24467a42f3fd3b1623c022a84558d3d, and inherited
  RCM, 6a58bda45bad44d86055b78a5026950acd5591a7, retain common
  moment commutators rather than replacing conditional fibers.
- FPT26 v2, RFO26 v2 and HCP26 v1 give the exact current-coefficient
  parent tests and raw-field transfer used only at their stated scopes.

The next useful step is a SAME actual-law bound for the signed
K_l pairing in NRT8 which uses the full uncolored kinetic evolution
and fixed-gap native field, beyond NRT12. No inverse conditional
covariance, source-prior replacement, Eulerian time compactness,
or infinite feature approximation has been assumed here.

Storage note: this text was created as a GitHub blob after the local
execution server disconnected; it has not been written into a branch
by this author. The parent owns the eventual commit and publication.

Version 2 preserves v1 and makes NLA's positive smooth classifier
approximation explicit before the distributional product rule.
No displayed estimate or scope has otherwise changed.
