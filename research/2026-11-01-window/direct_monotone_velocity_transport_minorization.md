# A positive two-mark minorization under a quantitative velocity slope

Date: 2026-11-02. Author: `/root/direct_route/audit_ock`.
Status: elementary proper-class result. The center has a fixed constant
stable law and the altered transport is autonomous and velocity-only.
No assertion is made for arbitrary source-dependent stable rows.

## MVT1. Statement

Let L be a scalar symmetric stable process with Levy measure
nu(dw)=c_sigma |w|^{-1-sigma}dw, 0<sigma<2. Let g be C1 with

    0<kappa<=g'(v)<=K,   |g(v)-v|<=r.

Consider V_s=v+L_s and X_s=x+integral_0^s g(V_u)du. Fix T>0, a compact
set of starting phases, and a compact target rectangle Q of positive
area in (x,v). There is a constant c_Q>0, depending only on these sets,
T,c_sigma,sigma,kappa,K,r, such that every endpoint law obeys

    Law_(x,v)(X_T,V_T) >= c_Q 1_Q(y,z)dy dz.                (MVT1)

This is a positive density COMPONENT, not a claim that the entire law
is absolutely continuous. In particular any two such endpoint laws
have common mass at least c_Q |Q|. It gives a precise positive
complement to SFA's flat-transport example.

## MVT2. An independent actual finite-mark channel

For R to be selected below, extract from the stable Levy measure the
finite positive density

    j_R(w)=(c_sigma/2)R^{-1-sigma} 1_(|w|<=R),
    lambda_R=integral j_R=c_sigma R^{-sigma}.

It is bounded above by nu everywhere. Thus L is the sum of an
independent compound Poisson process with this measure and a residual
symmetric Levy process L^res with measure nu-j_R. The residual has no
truncation drift and retains the upper stable maximal estimate

    P(sup_(s<=T)|L^res_s|>M)<=C T M^{-sigma},

uniformly in R. This estimate follows directly by splitting residual
marks at M/2, counting the larger marks, and using the L2 maximal
inequality for the centered smaller-mark martingale. Choose M so the
residual path is bounded by M with probability at least one half.
This choice is independent of the later choice of R.

Choose separated time bands I_1=[T/4,T/3] and I_2=[2T/3,3T/4]. The
event of exactly one extracted-channel jump in each band and no other
extracted-channel jump before T has probability

    p_R=exp(-lambda_R T)lambda_R^2 |I_1||I_2|>0.

Conditioned on that event, the two times t_1,t_2 lie in their bands
and the two marks z_1,z_2 are independent uniform marks on [-R,R].
All of this is independent of the residual path. This independence
is an actual property of the fixed Levy decomposition used here.

## MVT3. Exact mark map and uniform inverse bounds

Fix a residual path in the bounded event and put B_s=v+L^res_s. It is
uniformly bounded for initial velocities in the fixed starting compact
set. The final velocity is

    V_T=B_T+z_1+z_2.

To obtain a target final velocity z, first set w=z-B_T and require
z_2=w-z_1. Then the final spatial coordinate is

    X_T=x+integral_0^(t_1) g(B_s)ds
           +integral_(t_1)^(t_2) g(B_s+z_1)ds
           +integral_(t_2)^T g(B_s+w)ds.                   (MVT2)

As a function of z_1 the middle term is strictly increasing onto the
real line, with derivative in [kappa(t_2-t_1),K(t_2-t_1)]. Since
t_2-t_1>=T/3, a target spatial point y determines one unique z_1.
Moreover, all terms at z_1=0 are uniformly bounded: B, w, initial x,
and target (y,z) range over bounded sets, and |g(a)|<=|a|+r.
The lower derivative bound therefore gives a uniform bound |z_1|<=Z,
depending only on the stated parameters. It also bounds
|z_2|<=|w|+Z. Choose R strictly larger than both uniform bounds.

There is no circular dependence: the good residual-path probability
and its bound M were chosen using an upper estimate uniform in R.

For unrestricted marks the map (z_1,z_2)->(X_T,V_T) is a global C1
diffeomorphism. Indeed the final-velocity equation reduces inversion
to the preceding strictly increasing scalar equation. Its determinant
is exactly

    det = integral_(t_1)^(t_2) g'(B_s+z_1)ds,

because the two derivatives after the second jump cancel when the
velocity-sum constraint is imposed. Thus

    kappa(t_2-t_1)<=det<=K(t_2-t_1)<=KT.                    (MVT3)

For every target in Q the inverse marks lie inside [-R,R]^2. The
conditional mark density and change of variables therefore give a
conditional endpoint density at least 1/(4R^2 KT) throughout Q.

## MVT4. Averaging and scope

Average over the two jump times and all good residual paths. Their
joint probability is at least p_R/2. Hence one may take

    c_Q=p_R/(8R^2 KT)>0.

This proves MVT1 with all constants uniform over the stated class and
starting compact set. It also gives the usual contraction of bounded
observables between two such starting laws by their common component.

The lower derivative bound is the step absent from the flat-band
example: it prevents the mark-to-position map from losing rank.
Monotonicity with g'=0 allowed would not supply MVT3's inverse bound.

Finally, this proof conditions on a residual process independent of
the selected marks. That is justified for the constant Levy center.
For arbitrary source-dependent rows, removing a baseline channel does
not make the residual future trajectory independent of the selected
marks. The argument therefore cannot be transplanted to the original
rough-row target by merely repeating the same conditioning words.
