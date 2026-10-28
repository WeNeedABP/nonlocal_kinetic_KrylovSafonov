# A fixed-degree polynomial transport budget under actual stable renewal

Date: 2026-10-28. Root task continued by `/root/mixed_current`; the conditional
root-avoidance construction was supplied by `/root/reset_trace` and is
reconstructed below. Status: auxiliary candidate, fresh audit requested.

This closes the unspecified fixed-degree transport ratio in TBR5. It does
not make the degree-uniform limit valid, and PDO already disproves an argument
which tries to pay the inverse spatial scale from a generic residual ceiling.

## FPT1. Setting and conclusion

Use the one-dimensional bounded-jump stable law of NVC, with compact initial
phase support, 1<sigma<2, and polynomial spatial kernel exponent
`1<p_tail<sigma`. Fix a positive time interval [t_0,T]. At each observation
(t,x), let H_N be the monic degree-N polynomial orthogonal to all lower
degrees under the conditional velocity law, and put

    q_N=E[phi_r(x-X_t) H_N(V_t)^2].

For every FIXED N and all sufficiently small r,

    q_(N+1)/q_N<=C_N[1+log(1/r)]^2                         (FPT1.1)

uniformly in t in [t_0,T] and x in R. There is no constant uniform in N.

Consequently the global degree-N regression residual F_N from TBR satisfies

    F_N'(t)
      >=(1/2)int E[phi_r(x-X_t)Gamma_K Pi_N(t,x,V_t)]dx
                      -C_N[1+(1+log(1/r))/r] F_N(t).       (FPT1.2)

The Gamma term uses the TRUE original predictable kernel of this bounded-jump
law. In particular coefficient dependence on the initial color is retained.

## FPT2. Conditional polynomial lower bound by selected-mark root avoidance

Set epsilon=r^[1/(1+sigma)], delta=epsilon^sigma, and s=t-delta. Fix N>=1
and a compact past event `|X_s|+|V_s|<=B`, where B will later be uniform.
Let P(v)=sum_(k=0)^N a_k v^k be a nonzero real polynomial of actual degree
n<=N. Factor it over C:

    P(v)=a_n product_(j=1)^n(v-z_j).

Its coefficient vector satisfies

    ||a||_2<=||a||_1<=|a_n| product_j(1+|z_j|).             (FPT2.1)

Retain the even selected channel on `2epsilon<|w|<3epsilon`. On the positive
mark interval [2epsilon,3epsilon], delete intervals of radius epsilon/(4N)
around each `Re z_j-V_s`. The surviving set has length at least epsilon/2.
Prescribe exactly one selected jump in the first half of [s,t], with its
mark in this surviving set, and no other selected jump. Its conditional
probability is bounded below by a fixed positive constant; selecting a
past-dependent subset of marks does not change the deterministic channel.

Suppress unselected residual jumps larger than zeta_N epsilon, as in NVC4.
Choose zeta_N>0 small enough that conditional on the complete selected
skeleton,

    P_changed(sup residual increment>epsilon/(8N)|skeleton,F_s)<=1/2.

The likelihood is bounded by a finite constant depending on N but not r or
the polynomial. One can take zeta_N of order N^[-2/(2-sigma)], so a bound
of the form `exp(C N^[2sigma/(2-sigma)])` is sufficient. All drift corrections
vanish by evenness.

On the successful event, for every root with |z_j|<=2(B+5),

    |V_t-z_j|/(1+|z_j|)>=c_B epsilon/N.

For the remaining roots, |V_t|<=B+4 and the same ratio is bounded below by
a positive constant depending only on B. Taking c_B small enough gives

    |P(V_t)|>=||a||_2 (c_B epsilon/N)^N.                   (FPT2.2)

This also holds for a constant polynomial after adjusting the same constant.
The kinetic displacement from the ballistic parent is at most Cr, so the
polynomial observation kernel remains comparable to its parent value.
Transferring back through the bounded likelihood gives

    E[phi_r(x-X_t)P(V_t)^2|F_s]
       >=c_(N,B) epsilon^(2N)||a||_2^2
                         phi_r(x-X_s-delta V_s)             (FPT2.3)

on the compact past event. The retained residual motion is adapted throughout;
no path is frozen while changing a selected mark.

## FPT3. A global-in-x polynomial Gram lower bound

Uniform compact containment supplies B with

    inf_(0<=s<=T)P(|X_s|+|V_s|<=B)>=1/2.

On this event the ballistic parent position stays in a fixed compact set.
The polynomial kernel translation inequality gives

    phi_r(x-X_s-delta V_s)>=c r^(p_tail)phi_r(x).

After averaging (FPT2.3),

    E[phi_r(x-X_t)P(V_t)^2]
       >=c_N epsilon^(2N)r^(p_tail)phi_r(x)||a||_2^2.       (FPT3.1)

The opposite translation inequality and the uniform position moments give

    p_r(t,x)=E phi_r(x-X_t)<=C r^(-p_tail)phi_r(x).

Thus the posterior polynomial moment Gram matrix G_N satisfies

    a^T G_N a>=c_N r^(beta_N)||a||_2^2,
    beta_N=2N/(1+sigma)+2p_tail.                            (FPT3.2)

This quantitative statement is stronger than merely knowing that the
posterior velocity law has full support.

## FPT4. Exponential tails control multiplication by velocity

The global posterior tail calculation in TBR4 gives, for every fixed k,

    E_obs[|V|^k 1_(|V|>L)]
                        <=C_k r^(-2p_tail)exp(-cL).         (FPT4.1)

For a polynomial P of degree at most N,
`|P(v)|^2<=C_N||a||_2^2(1+|v|^(2N))`. Dividing the resulting tail bound
by (FPT3.2) yields

    E_obs[V^2 P(V)^2 1_(|V|>L)]/E_obs[P(V)^2]
       <=C_N r^[-(beta_N+2p_tail)]exp(-c_N L).              (FPT4.2)

Choose L=C_N'[1+log(1/r)] with a sufficiently large fixed C_N'. The right
side is at most one. On |V|<=L the same ratio is at most L^2. Therefore

    E_obs[V^2P(V)^2]
                   <=C_N[1+log(1/r)]^2 E_obs[P(V)^2].       (FPT4.3)

The monic polynomial H_(N+1) minimizes its L2 norm among all monic degree-
(N+1) polynomials. The competitor V H_N is monic of that degree, so

    q_(N+1)<=E[phi_r V^2 H_N(V)^2]
                         <=C_N[1+log(1/r)]^2 q_N.

This proves (FPT1.1).

## FPT5. Global fixed-degree entropy balance and exact limitation

The local polynomial predictor identity from TBR5 is

    partial_t f_N+partial_x <V L_N^2>
       =<Gamma_K Pi_N-2L_N L_K Pi_N>
                          -2(b_N)_x <L_N V^(N+1)>.

Its actual-kernel source satisfies
`Gamma_K Pi_N-2L_N L_K Pi_N>=Gamma_K Pi_N/2-C_N L_N^2`.
Orthogonality and bounded score give

    |2(b_N)_x<L_N V^(N+1)>|
           <=C_phi f_N r^(-1)sqrt(q_(N+1)/q_N).

Equation (FPT1.1) now proves the local version of (FPT1.2). For fixed N,r,
the predictor has posterior norm <=1, so (FPT3.2) gives a uniform-in-x bound
on all its polynomial coefficients. Every velocity moment is integrable;
therefore its flux <V L_N^2> is L1 in x, uniformly on the finite time interval.
Smooth expanding spatial cutoffs have vanishing flux contribution, proving
the global integrated inequality. The same bounds pay all collision terms.

For t_0<t_1 this yields the actual polynomial-predictor jump-energy budget

    (1/2)int_(t_0)^(t_1)int<Gamma_K Pi_N>dxdt
       <=F_N(t_1)-F_N(t_0)
                    +C_N[1+(1+log(1/r))/r]
                                      int_(t_0)^(t_1)F_N(t)dt.

This is a finite-degree estimate, not a target resolution. Its constants may
grow rapidly with N, and the inverse spatial scale remains. More decisively,
`polynomial_degree_observation_floor.md` gives an all-time exact-label free
law where EVERY velocity predictor retains a spatial-observation risk at
least `c r^gamma/sqrt(log(1/r))` with gamma arbitrarily small. Thus generic
degree approximation alone cannot make the current absolute transport budget
vanish. A stable-law argument must still exploit a signed temporal renewal
effect or a stronger relation to the positive Gamma production.
