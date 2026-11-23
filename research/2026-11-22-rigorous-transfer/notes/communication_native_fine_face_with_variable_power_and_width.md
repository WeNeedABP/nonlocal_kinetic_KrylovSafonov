# Native fine faces with a variable power and separate physical widths

Date: 22 November 2026. Author: `/root/original_communication`.
Identifier: **NCV35**.
Status: proved parameter-uniform corollary of NCF35 and JEM35. The completed physical current and the covariance derivative remain separate obligations.

## 1. Exact native ancestry

Use NCF35, `challenge_native_cap_uniform_gaussian_fine_face.md`, exact **6e9d78fadc0ca0422e358a267e57f2a5f27a593c**, independently audited at **e86f8b7ccf840c61fc87d7c53d02d7b594bcae86**. Its complete native source, cap, and active-pair hypotheses are retained. In particular H is the global plateau, the two actual active heights obey the native logarithmic gap, and

    k=beta H/p,  beta H>=1,  0<p<=1/4,
    w_i=(1-f_i/H)^k,  h_i=-log w_i,
    q=beta c_phi/(2 log 2).                                    (V1)

At each actual opposite active source pair, NCF9 gives

    p(h_0+h_1)>=q log(1/d_0)-2 beta c_phi c_0.                  (V2)

Use the SAME phase prior mu, of mass M, the SAME Gaussian observer, and the actual field weights. Thus

    P=K_Gamma*(A_t#mu),  a_i=K_Gamma*(A_t#(w_i mu)),
    E=int P^(1-2p)a_0^p a_1^p.                                 (V3)

JEM35, exact **c5d03e8118dcee2dbfcb4ab87d0aea1b8eecc1b1**, independently audited at **d59c419f35e9e033b8c2c81dfd1e460cda3097b7**, supplies its actual two-source conditional measure Pi of mass E. For xi_i=Gamma^(-1/2)(y-A_t z_i), N=|xi_0|^2+|xi_1|^2, and fixed 0<c<1/2,

    int exp[p(h_0+h_1)+cpN]dPi <= (1-2c)^(-2dp) M.             (V4)

No coefficient-row, carrier, or posterior is changed.

## 2. Separate physical widths remove the hidden p-constant

Assume positive numbers r_v,r_x satisfy

    |pi_v A_t^(-1)Gamma^(1/2)xi|<=C_obs r_v |xi|,
    |pi_x A_t^(-1)Gamma^(1/2)xi|<=C_obs r_x |xi|.               (V5)

The native gauge then gives, for the actual opposite source pair,

    d_0(z_0,z_1)<=C [r_v sqrt(N)+r_x^(1/(1+sigma))
                                           N^(1/(2+2sigma))]. (V6)

Put eta=pN and

    ell_p = r_v/sqrt(p)+(r_x/sqrt(p))^(1/(1+sigma)).             (V7)

Since sigma>0, V6 is at most C ell_p(1+eta)^(1/2). Combining V2 and V4, before integrating, gives

    1 <= exp[2 beta c_phi c_0] d_0^q exp[p(h_0+h_1)],

while

    d_0^q exp(-cpN)
      <=C^q ell_p^q (1+eta)^(q/2)exp(-c eta)
      <=C_(q,c,C_obs,d,sigma) ell_p^q.                         (V8)

The last supremum is finite and contains no p. Also the factor in V4 is uniformly bounded for 0<p<=1/4. Therefore

    E <= min{M, C_(beta,C_obs,d,sigma,c_0,c_phi) M ell_p^q},
    q=beta c_phi/(2 log 2),                                    (V9)

UNIFORMLY in p, alpha, the classical stage, the cap radius, and the actual phase prior. The constant may depend on beta. This is a refinement of NCF16, not a new source estimate. It separates the velocity and snowflaked position widths instead of putting their p-dependence into a single unspecified constant.

## 3. A common kinetic amplitude

Let tau=T-t. Suppose a positive amplitude a=a(t) gives

    r_v=sqrt(a) tau^(1/sigma),
    r_x=sqrt(a) tau^(1+1/sigma).                               (V10)

A fixed common covariance shape satisfying V5 is enough; no differential equation for that covariance is asserted here. Then V9 becomes

    E(t)<=C_beta M tau^(q/sigma)
       *[(a/p)^(1/2)+(a/p)^(1/(2+2sigma))]^q.                  (V11)

The position exponent in this expression is essential. Replacing it by the velocity exponent when a/p<1 would give an unjustified stronger fine face.

For example, let

    p(t)=p_0(tau/T)^A,
    a(t)=a_0[p(t)/p_0]^b,
    A>0,  0<p_0<=1/4,  a_0>0.                                (V12)

The coarse values p_0 and a_0 are fixed. If b>1, then, for sufficiently small tau,

    E(t)<=C M tau^[q(1/sigma+A(b-1)/(2+2sigma))].              (V13)

Thus the native algebraic fine face IMPROVES even though p tends to zero. If b=1 its exponent remains q/sigma. If b<1 the sufficient condition A(1-b)<2/sigma gives the positive exponent q[1/sigma-A(1-b)/2]. All constants here may depend on the displayed fixed coarse parameters, but not on tau or alpha.

## 4. The actual favorable power derivative survives

Keep c_power=kp=beta H fixed as p varies. At a fixed actual prior and a fixed covariance, VPC35, `communication_variable_power_field_entropy_clock.md`, exact **3f0a1192dfef109341957e59944a743e55322106**, gives

    partial_p log(P^(1-2p)a_0^p a_1^p)
      =-sum_i KL(Q_i^k || Q_base),                            (V14)

where Q_base is the actual Gaussian source posterior and Q_i^k is its u_i^k tilt. Therefore p'(t)<=0 contributes the FAVORABLE term

    -p'(t) int P^(1-2p)a_0^p a_1^p
                         *sum_i KL(Q_i^k||Q_base).             (V15)

The derivative of k(t)=beta H/p(t), including the negative k' u_i^k log u_i term, is already included in V14. If the covariance also changes, its full derivative is a DIFFERENT current and must be retained separately. V15 does not cancel it by definition.

The FPC scalar source interpolation also remains exactly

    2 beta C M^(1/(beta H)) E^(1-1/(beta H)).                   (V16)

Consequently the root E^(1/(beta H)) has source debit 2C M^(1/(beta H))/H, with a fixed root exponent even while p changes. No new source birth is created by rewriting the power parameter.

## 5. Parameter order and the unresolved current

At the native entrance only p_0 is used. Choose alpha,H,beta,p_0 and the fixed coarse covariance first, then choose the classical approximation so that the own entrance heights satisfy beta F_i(0)/p_0 ->0. The initial power weights tend to one. The future decrease of p does not require a new approximation at every time: V2 and V9 hold for the fixed actual classical fields at every t<T and every finite k(t). Finite terminal bands can be used before taking the terminal limit.

Keeping a_0 fixed preserves the usual positive coarse Gaussian overlap. If a proposed current argument changes a_0 with H or another limiting parameter, its ACTUAL coarse overlap must be retained; this note does not supply a uniform lower bound for a collapsing entrance covariance.

V9--15 make the native fine face and the favorable power derivative compatible with a rapidly decreasing p and a narrower covariance. They do not prove that the physical completed current plus the covariance derivative has an integrable negative part. In particular they do not turn the absolute growing-headroom error of FHR35 into a relative entropy error, and they do not import the passive RFC/CFC cancellation into field colors. Those are precisely the remaining current obligations.
