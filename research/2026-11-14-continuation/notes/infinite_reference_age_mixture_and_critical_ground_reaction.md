# An infinite reference-age mixture with a constant native fine budget

Date: 2026-11-14 UTC. Author: /root.
Abbreviation: **IRA**, version 1.
Status: positive observation construction and exact full current; independent audit requested. The signed covariance plus terminal-ground reaction remains open.

This is a mixture of INDEPENDENT VELOCITY-reference ages at one actual physical time. It is not LCP's mixture of actual physical-source descendants. Its terminal velocity weight permits integration to infinite reference age while preserving the original constant fine budget. Integration by parts removes the upper age face exactly. A specific terminal-ground dilation reaction replaces that face, and is retained below.

## 1. Exact original population and reference kernel

Keep the actual original first-product population and all its continuations:

    M_t = int_a^min(t,b) B_s^orig P_(s,t)^orig ds,
    B_s^orig(dx,dv,di)=m_(s,i)(dx)r_0(v)dv,
    M_a=0.

The original row q(t,x,v,w) is even in w and satisfies the fixed structural bounds. Keep JBP's terminal interval b<T_-<T_+<T_1 and t=T-tau, with 0<tau<=H on the fixed strip. Choose tau_*>eH and tau_*>e, and write

    z(tau)=log(tau_*/tau)>1.

Use the NGB Student sender weight g(v), and a separate terminal velocity weight and output weight

    k(w)=exp(-<w>^beta),   h(f)=exp(-<f>^beta),   0<beta<1.

Fixed harmless positive normalizations may be absorbed in all finite measures. In particular k<=C g and k<=C eta, where eta=r_0g/a_* is the actual natural product receiver. Let p_A(y) be the EXACT isotropic stable velocity density of exp(A L_0), with the convention of SVS. Define

    K_tau(y)=int_tau^infinity p_A(y) dA/A.                 (IRA1)

K_tau is positive and even but is NOT an integrable probability density. From SVS's near/far bounds,

    K_tau(y)<=C(tau^(1/sigma)+|y|)^(-d),
    |grad K_tau(y)|<=C(tau^(1/sigma)+|y|)^(-d-1).         (IRA2)

Indeed, when |y|>=tau^(1/sigma), split the age integral at A=|y|^sigma and use p_A<=C min(A^(-d/sigma),A|y|^(-d-sigma)). The inner region follows from the first bound alone. The derivative estimate follows identically from SVS12.

Stable scaling gives the exact identity

    div_y(y p_A(y))=-sigma A partial_A p_A(y).

Consequently

    partial_tau K_tau=-p_tau/tau,
    div_y(y K_tau)=sigma p_tau.                          (IRA3)

The upper age endpoint vanishes pointwise since p_A(y)<=CA^(-d/sigma). Differentiating the integral is justified at every positive tau by IRA2 and the corresponding derivative bounds. No finite age face at infinity is suppressed.

## 2. A finite observation measure despite infinite reference-age mass

At an actual parent (t,x,v,i), set W=v+y and

    F=x+tau W+epsilon Z,    Z standard Gaussian,

where epsilon>0 is FIXED along every characteristic. Define the finite observation measure

    E_(N_(T,tau)) Phi(F,I)
      =z^(-1) E_(M_t,Z) int K_tau(y)
          g(V) k(V+y) h(F) Phi(F,I)dy.                  (IRA4)

Only F and the fixed parameters are observed. Neither the reference age nor y nor the original source time is exposed. This is a weighted finite-measure experiment, not an assertion of a conservative new physical law.

For every bounded integrable b>=0, the exact stable density bounds give

    int_tau^infinity P_A b(v) dA/A
      <=C_b[1+log_+(1/tau)]<=C_b z,                    (IRA5)

uniformly in v: on A<=1 use ||b||_infinity, and on A>=1 use CA^(-d/sigma)||b||_1. Thus IRA4 has structurally bounded total mass, dominated after integrating y,Z by C g(V)dM_t. This applies both to b=k and b(w)=|w|^p k(w) for every fixed finite p. It follows that

    E_N |F-X|^p <= C_p(tau^p+epsilon^p),   0<p<=1,       (IRA6)

with the finite population mass included. The bound uses |W|^p k(W), not an unweighted high moment of original V or of an infinite-age copy.

At each fixed positive tau and epsilon, the output densities p_i(f) are smooth and positive whenever the corresponding parent mass is nonzero. Put

    p=p_0+p_1,  u=p_1/p,
    R(T,tau)=int p(f)u(f)(1-u(f))df=E_N|I-u(F)|^2.        (IRA7)

## 3. Genuine source floor and constant native fine budget

At a product birth, the spatial output kernel is explicitly obtained by setting w=(f-x-epsilon Z)/tau:

    z^(-1)h(f)tau^(-d)
       E_Z[k(w) int r_0(v)g(v)K_tau(w-v)dv].             (IRA8)

On the retained compact birth/output sets, for tau in the buffered source strip and 0<epsilon<=1, restrict |Z|<=1 and v to a fixed compact ball. The reference integral may be restricted to A in [A_0,2A_0] with A_0>H. Its continuous strictly positive stable density has a positive minimum on the resulting compact set. All remaining factors in IRA8 are positive with structural lower bounds there. The actual two-color source masses from JBP therefore give a predictor-uniform source floor c_src>0, uniformly in epsilon. No propagated density theorem is used.

The SAME original sharp spatial decoder theta_alpha(t,x) has linear native fidelity under g(V)dM_t. By IRA5, insertion of the entire infinite-age observation weighting preserves that bound. By IRA6 its observation is within the same moment scale tau of X when epsilon<=tau. Hence the same separated-level classifier and horizon-to-physical-time layer cake as JBP17 give

    int_(z_0)^M int_(T_-)^(T_+) R(T,exp(-z))dT dz
        <=C_fine+o_j(1),                                (IRA9)

for every fixed finite M, epsilon<=exp(-M), and M<=c_f/alpha, in the prescribed native order. A constant shift between z=log(tau_*/tau) and -log tau changes only fixed endpoints. Constants depend on the chosen fixed k,h, not on M or the lower reference age. This fine theorem does not use a new modulus for a Bellman field.

There is also a useful SAME-field receiving bound. Write B for the NGB Bellman field, to distinguish it from the output F. On A<=1, SVS17 and k<=Cg give

    P_A[k|B-i|](v)<=Cg(v)(|B(v)-i|+A A_gB(v)).

On A>=1, p_A<=CA^(-d/sigma) and k<=C eta give

    P_A[k|B-i|](v)
       <=CA^(-d/sigma)int eta(w)|B(w)-i|dw
       <=CA^(-d/sigma)(|B(v)-i|+A_gB(v)).                (IRA10)

The last inequality is the literal natural product-channel receiving identity: its constant-rate product half is dominated by its full even completion, whose receiving loss is at most C|B-i|+C A_gB. Integrating IRA10 and the small-age estimate against dA/A, multiplying the SENDER g(v), and dividing by z yields a native O(d_j) receiving-value budget for B(t,X,W) under IRA4. It does not evaluate B at a later time or spatial point.

## 4. Exact complete current and its terminal-ground reaction

For each fixed parent x,y,Z and parameters put

    G(v;y)=g(v)k(v+y)h(x+tau(v+y)+epsilon Z).

At a positive symmetric physical mark cutoff define

    J_ell=E_N[-G(V;y)^(-1) int_(|w|>ell)q(w)
        {G(V+w;y)|I-u(F+tau w)|^2
                        -G(V;y)|I-u(F)|^2}nu(dw)].       (IRA11)

All physical jumps are present. The reference increment y is held fixed in this physical action, so W and F shift by w and tau w respectively. Let J be the full symmetric-PV limit.

Let S be the actual birth loss obtained by replacing M_t with 1_(a,b)(t)B_t^orig in IRA4 and using |I-u(F)|^2. Let the UNNORMALIZED lower-reference-age face be

    L_tau=E_(M_t,Z) int p_tau(y)g(V)k(V+y)h(F)
                                      |I-u(F)|^2dy.      (IRA12)

The posterior here is the ONE mixture posterior u, including on this face. Define the signed terminal-ground quantity

    D_k=E_N[(W-V) dot grad log k(W) |I-u(F)|^2].           (IRA13)

The complete exact identity is

    partial_tau R
       =J-S+R/(tau z)
           -(sigma+1)L_tau/(tau z)-D_k/tau,
    R(T,T-a)=0.                                         (IRA14)

Here is the calculation of the additional terms. The derivative of 1/z is 1/(tau z^2), giving R/(tau z). The lower endpoint in IRA1 gives -L_tau/(tau z). Explicit reverse time and actual transport leave the copy velocity y, so their action on the weighted squared loss is

    z^(-1) E int K_tau(y)g(V)k(W)
                 y dot grad_F[h(F)|I-u(F)|^2]dy.

Since grad_y on h(F)|I-u(F)|^2 equals tau grad_F, integration by parts using IRA3 converts this into

    -sigma L_tau/(tau z)-D_k/tau.

The derivative of k is essential. Dropping it would give a false critical current estimate. With k(w)=exp(-<w>^beta),

    (W-V) dot grad log k(W)
        =-beta (W-V) dot W <W>^(beta-2),                 (IRA15)

which has no fixed sign.

## 5. Legality, full tails, and the physical covariance form

All identities first hold with finite reference-age cutoffs, finite velocity/output cutoffs, and a positive symmetric physical mark cutoff. At fixed tau>=tau_f>0, K_tau<=C_tau and k and its derivatives are integrable. Output-L1 bounds for differentiated Gaussian kernels then justify the full physical paired-small passage and the Bayes-density chain rule exactly as in PRC-L/SBO. The first two logarithmic velocity derivatives of G are bounded structurally for tau<=H. No derivative of q is taken.

For the y integration by parts, IRA2 and the terminal factor k(V+y) make the outer boundary vanish; truncation followed by integration in the finite parent measure is legitimate using its bounded sender factor and the integrable derivatives of k. Near y=0 there is no boundary at fixed positive tau. In particular the signed reaction is absolutely integrable. One elementary uniform bound is

    int K_tau(y)|y||grad k(v+y)|dy<=C,                   (IRA16)

uniformly in v,tau: for |y|<=1 use C|y|^(1-d)||grad k||_infinity, and for |y|>1 use |y|^(1-d)<=1 and ||grad k||_1. Consequently |D_k|<=C M_t(1)/z. This is an ADDITIVE bound, not a structural multiple of R, and it does not close IRA14.

The full large physical part is always handled as a complete receiving loss plus the bounded original outgoing rate. Applying the PRC paired-small algebra to G gives

    J<=C_0 R-(1/2)D_sm-R_lg+S_cov,                       (IRA17)

where D_sm and R_lg use Q_G=qG(V+w;y)/G(V;y) and the complete physical receivers. In this experiment

    S_cov=int p(f)int_(|w|<=1)Cov_N(I,q(t,X,V,w)|F=f)
                                     delta^2_(tau w)u(f)nu(dw)df.

The latent reference mixture has not made the physical row color independent.

## 6. A new precise critical signed-prefix criterion

Suppose one could prove, for a structural C_1 and every required fine prefix, the native-vanishing-error inequality

    int_T int_(tau_f)^(T-a) z exp[-(C_0+C_1)tau]
       [S_cov-D_k/tau-(sigma+1)L_tau/(tau z)]d tau dT
    <=int_T int_(tau_f)^(T-a) z exp[-(C_0+C_1)tau]
       [(1/2)D_sm+R_lg+C_1 R]d tau dT + E_native.         (IRA18)

Then multiply IRA14 by z exp[-(C_0+C_1)tau]. Its logarithmic derivative is -1/(tau z)-(C_0+C_1), so the coefficient-one critical clock cancels exactly. The zero initial face and genuine source floor give

    int_T R(T,tau_f)dT >= c/z(tau_f)-o_native(1)          (IRA19)

for each fixed fine prefix. Integrating over fine logarithmic scales produces c log M, which contradicts the CONSTANT bound IRA9 by choosing a sufficiently large finite M and then the prescribed floor/native parameters. This is a conditional implication only.

Relative to the accumulated PHYSICAL-source route, IRA has no intermediate physical-source-age fine trace and no finite upper-reference-age face. It has instead the exact terminal-ground reaction D_k, together with the genuine spatial physical-row covariance. Neither is bounded at the required signed strength in this note. IRA16 alone is far too weak after the critical integrating factor.

Removing k is not a free repair: K_tau has infinite total reference-velocity mass. The output weight h can make each positive-tau experiment finite, but then velocities of size 1/tau can carry macroscopic spatial observation noise. IRA5--6 with fixed integrable k no longer give the constant native fine budget. No closing result is claimed for that different experiment.

## Source bindings and next action

- SVS v1, `9dce9829c633bccbe2fe62fb62fa0976eafd9fa4`: exact stable kernel bounds and velocity receiving fidelity.
- NGB v2, `2c07b3240b5265ba83bfe59e03f373e114d57ef8`, and NLA v2, `a0b78dd9cf86ae5c47327a3028c7754b878fd8e9`: SAME field, actual Student law, original-source conversion and linear native errors.
- JBP v1, `8435117a14ed78899841d99957ccb64c3d01d5e1`: original population, genuine source masses and fine classifier.
- SBO v1, `788fb00422363ef647e102acf5cb263df3f57cf8`, PRC and PRC-L: fixed-floor chain rule and full physical covariance ledger.

The next mathematical action is to test IRA18 using the SAME-field reference-velocity receiving budget and paid velocity regularization, with the lower face L_tau and terminal-ground reaction kept together. The exact target remains unresolved.
