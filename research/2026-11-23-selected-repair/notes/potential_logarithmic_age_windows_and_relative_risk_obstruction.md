# A broad logarithmic observer window does not uniformly reduce relative loss

Date: 23 November 2026 UTC. Author: `/root/repository_history`.
Identifier: **LAO37**.
Status: proved auxiliary scale-mixture obstruction and calendar bookkeeping;
independent audit requested. No obstruction to every possible multiscale
observer or to the target theorem is claimed.

## 1. The proposed gain and its precise limitation

Averaging an observation profile over a logarithmic window can make
its ABSOLUTE scale derivative O(1/L). The sufficient closing criterion
SLC37, `root_sublinear_penalty_losses_conditional_closure.md`, would
benefit from a vanishing RELATIVE clock coefficient. These are different
claims. The calculations below show that the former does not imply
the latter, even for balanced two-label Gaussian experiments.

The Gaussian risk formula is the explicit one in TAS37,
`975414671e8a31d586673f13a5dfd3528288bfc5`. RTO35,
`b892602da21bb595d11a16dc13a3cc885e57455c`, and its fixed-terminal
calendar are used only for the bookkeeping discussion in section 5.
No new law or covariance mixture is substituted into that construction.

## 2. A revealed logarithmic scale window

Fix the original 0<sigma<2. Let K_a be the one-dimensional centered
Gaussian of variance a^(2/sigma). Here a>0 is an observer resolution
parameter, not a declaration that this Gaussian family is the physical
stable semigroup. Put balanced hard labels at -1 and +1. Its quadratic
Bayes risk is

    J(a)=phi(4a^(-2/sigma)),
    phi(s)=(1/4)exp(-s/8) E sech(sqrt(s) Z/2),            (L1)

where Z is standard normal. J is strictly positive, bounded by 1/4,
and decays faster than every power as a decreases to zero.

If the logarithmic scale is revealed before minimizing the decision,
the averaged risk is exactly

    J_L(h)=(1/L)int_0^L J(exp(s)h)ds
           =(1/L)int_h^(exp(L)h) J(a)da/a.               (L2)

Differentiation gives the exact endpoint identity

    h partial_h J_L(h)=[J(exp(L)h)-J(h)]/L.              (L3)

Thus the absolute log-scale derivative is at most 1/(4L). To test a
uniform relative claim, fix a_0>0 and take h_L=exp(-L)a_0. Then

    L J_L(h_L) -> I(a_0):=int_0^(a_0) J(a)da/a in (0,infinity),
    [h_L partial_h J_L(h_L)]/J_L(h_L)
                                      ->J(a_0)/I(a_0)>0. (L4)

The integrability at zero follows from L1. Hence no bound of the form
`|h partial_h J_L|<=C J_L/L`, with C independent of L and of the
resolution, can follow merely from logarithmic averaging. The risk
and its absolute derivative are both of order 1/L at this edge of
the window; dividing them cancels the apparent gain.

## 3. Hiding the scale does not automatically repair this example

Let the common noise kernel instead be

    k_(h,L)(x)=(1/L)int_h^(exp(L)h) K_a(x)da/a,

with the scale hidden from the decision. At h=h_L define

    H_L(x)=L k_(h_L,L)(x)=int_(a_0 exp(-L))^(a_0) K_a(x)da/a,
    H_infty(x)=int_0^(a_0) K_a(x)da/a, x!=0.

H_L increases to H_infty. H_infty is positive and finite away from
zero; its singularity at zero is of order 1/|x|. For the balanced
atoms, direct conditional variance gives the hidden-scale risk

    B_(h,L)=(1/2)int k_(h,L)(y-1)k_(h,L)(y+1)
                         /[k_(h,L)(y-1)+k_(h,L)(y+1)]dy. (L5)

The harmonic product of the two H_L factors is bounded by their
minimum. This minimum is integrable: near either singular point
y=plus/minus 1 the OTHER factor is bounded, and at infinity both
have Gaussian tails at the largest scale a_0. Monotone convergence
therefore gives

    L B_(h_L,L) -> B_infty in (0,infinity).              (L6)

Let r_L be the actual hidden-scale posterior at h_L and let r_infty
be the posterior formed from H_infty. Away from the two source points,
r_L converges to r_infty and 0<r_infty<1. The exact quadratic-risk
kernel derivative (the old decision Euler identity) gives

    h_L L partial_h B_(h_L,L)
       =int mu(dz)int [K_(a_0)(y-z)-K_(h_L)(y-z)]
                                           [xi(z)-r_L(y)]^2dy. (L7)

The first term converges by bounded convergence to a strictly positive
finite number C_infty. The second term tends to zero. To check the
latter without exchanging a concentrating density and a pointwise
limit, write y=z+h_L^(1/sigma)Z under K_(h_L). For fixed Z, the
same-source H_L factor is at least a positive Z-dependent constant
times h_L^(-1/sigma), by restricting its scale integral to [h_L,2h_L].
The opposite-source H_L factor stays bounded. Thus r_L at that output
converges to the correct source label. Bounded convergence in Z proves
the assertion.

Combining L6--L7 gives

    [h_L partial_h B_(h_L,L)]/B_(h_L,L)
                                    ->C_infty/B_infty>0. (L8)

This is the analogous relative-loss obstruction with the scale hidden,
using the correct new posterior throughout. It is not an argument that
the hidden and revealed risks are equal.

As an even simpler kernel diagnostic, in any dimension d,

    k_(h,L)(0)=const h^(-d/sigma)
                          [1-exp(-dL/sigma)]/(dL/sigma).

Its relative log-scale derivative at zero is exactly -d/sigma,
independent of L, despite the O(1/L) total-variation derivative bound.

## 4. What extra premise a relative gain would require

For the revealed window, an estimate that spread a fixed proportion
of the endpoint risk over a positive proportion of the entire log
window could change L4. Such a spread estimate is an additional
property of the actual evolving prior and its ambiguity. It is not
a consequence of the endpoint identity L3 or of an absolute norm
bound. The rare-packet obstruction in TAS is another way a small
risk can concentrate on a restricted range of scales.

This note does not exclude a native spread theorem. It identifies
why the uniform relative O(1/L) coefficient cannot be inserted into
SLC solely by broadening an arbitrary observer profile.

## 5. The actual RTO calendar also has to be rebuilt honestly

For a fixed physical terminal T and current age h=T-t, representing
the enlarged age exp(s)h by a future terminal requires

    T_s(t)=t+exp(s)(T-t),
    T_s'(t)=1-exp(s).                                   (L9)

Except at s=0, this terminal moves with calendar time. RTO's existing
copy formula is for a FIXED terminal. Its literal own-time cap is
min(a,A_cap(T_s-u)^(2/sigma)). Differentiating a moving T_s changes
that cap for every affected future mark, with the nonzero derivative

    (2A_cap/sigma)(T_s-u)^(2/sigma-1)
                  1_(a>A_cap(T_s-u)^(2/sigma)) T_s'(t),

apart from the null threshold set. Those covariance changes act in
the future directions L_u, not only the current physical direction
L_t. They are not already paid by the old fixed-terminal copy reserve.
Any new average must retain this extra material/covariance current.

Alternatively, choosing larger terminals and keeping them fixed avoids
that particular moving-terminal derivative, but the corresponding
positive-age channels do not become fine when t approaches the old
terminal T. Thus the inherited native fine strip is not automatic.
Neither convention is ruled out; both require their own complete
current and endpoint verification.

The proved negative conclusion is deliberately limited: logarithmic
age averaging provides an absolute smoothing identity, but provides
no universal vanishing relative clock for these elementary risks,
and cannot be grafted onto RTO while ignoring its changed calendar.
