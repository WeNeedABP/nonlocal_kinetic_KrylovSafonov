# Galilean Bregman current and the explicit sheared occupation

Date: 2026-11-15 UTC. Author: `/root/spatial_trace`.
Abbreviation: **GBC**, version 1.
Status: exact positive-dissipation refinement of GSL; independent audit
requested. The one-sided signed-current estimate remains open.

GSL pays an unshifted Bellman term and keeps a general-row difference
acting on a shifted-field difference. A convex transform of its SAME
harmonic error supplies an additional nonnegative Bregman term with the
ACTUAL original row. Its unshifted part still has a vanishing native
budget, including an explicitly paid change-of-ground cross term.
The full source and terminal faces remain those of GSL.

The final section records the exact e/-e symmetry. Both the row and
field increments change sign, so their principal product is even. Its
averaging introduces a weighted sheared occupation; no cancellation is
obtained by replacing that measure with the original one.

## 1. Notation and a conditional native bracket bound

Use all sources, times, fields and complete natural laws of GSL v1,
`spatial_ground_conjugated_galilean_shear_and_native_row_defect.md`,
blob `03a0b2b480ae49193e12665f8cb1baeb61fc7044`. In particular

    h_i=i+(1-2i)U,       f_i=i+(1-2i)F,
    H_0=F,              H_1=1-F^-,
    B_i(ds,dx,dv)=kappa 1_(I_src)(s)ds mu_i^X(s,dx)eta(v)dv,
    d_src=sum_i int H_i dB_i<=C d_j.

Their total source mass M_src=sum_i B_i(whole space) is structural and
finite. Every source is a literal later product reset with the unchanged
bit and complete actual continuation. All times are before the common
reward. Write Gamma_Q F=int q g(v+w)/g(v) |F(v+w)-F(v)|^2 nu(dw).

Besides GSL3's conditional full absolute curvature, one has

    E_(s,z) int_s^T1 Gamma_Q F(r,Z_r)dr<=2 H_i(s,z).  (GBC1)

Here is a direct limiting argument, so no instantaneous receiving
bracket is presumed. Let F_n be NGB's smooth upper Bellman approximant.
Before the reward its drift is -J_n, with J_n>=0, and F_n>=U.
The square identity, stopped first and then delocalized, gives

    E int_s^T Gamma_Q F_n
       =E F_n(T)^2-F_n(s)^2+2E int_s^T F_n J_n
       <=2 F_n(s)<=2F(s).

For color one use the square of 1-F_n instead:

    E int_s^T Gamma_Q F_n
       =E(1-F_n(T))^2-(1-F_n(s))^2
                            -2E int_s^T(1-F_n)J_n
       <=E[1-U(T)]=1-U(s)<=H_1(s).

The first estimate also uses E int J_n=F_n(s)-E F_n(T) and
F_n(T)^2<=F_n(T). Local-uniform convergence at every finite phase
and full-mark Fatou yield GBC1. The same proof works conditionally
after each actual source state. Therefore

    sum_i int B_i E int_s^T1 [A_gF+Gamma_Q F]dr
                                      <=C d_src.    (GBC2)

## 2. Convex harmonic shear and an actual-row Bregman term

Fix a C^2 convex nondecreasing Phi on [0,1], with

    Phi(0)=0,    Phi(1)=1,    Phi(1/2)>0.

Thus 0<=Phi(y)<=y. Constants may depend on its fixed first and second
derivative bounds. At anchor T in J and physical time r<=T, abbreviate

    z_e=(x-(T-r)e,v+e),      q_e(r,z,w)=q(r,z_e,w),
    b_e=q-q_e,              g_e(v)=g(v+e),
    rho_e=g_e/g,            H_e^i=h_i(r,z_e),
    W_e^i=rho_e Phi(H_e^i).

The unweighted H_e^i solves D_(q_e)^(g_e) H_e^i=0 because the Galilean
shear commutes with transport. Define, at the ORIGINAL actual sender,

    B_(q,g_e)^Phi(H)
      =int q(r,z,w) g_e(v+w)/g_e(v)
        {Phi(H(v+w))-Phi(H(v))
                         -Phi'(H(v))[H(v+w)-H(v)]}nu(dw)>=0.   (GBC3)

The coefficient is q, not q_e. The full physical marks and natural
canonical drift are retained. The latter cancels exactly in the
convex chain-rule remainder.

The full ground-conjugation and chain rule give

    D_q^g W_e^i
       =rho_e Phi'(H_e^i) L_(b_e)^(g_e) H_e^i
          +rho_e B_(q,g_e)^Phi(H_e^i)
          +R_e^q W_e^i,                            (GBC4)
    R_e^q=L_q g_e/g_e-L_qg/g.

One direct check is
D_q^g(rho_e f)=rho_e D_q^(g_e)f+rho_e R_e^q f.
Since D_q^(g_e)H_e=L_(q-q_e)^(g_e)H_e, applying the convex chain
rule gives GBC4. GSL9--10, with the SAME actual q frozen in both
potentials, imply |R_e^q|<=C min(|e|,1)<=C_0. Consequently the clock
c_s(r)=exp[C_0(r-s)] makes the final reaction term
c_s(R_e^q+C_0)W_e nonnegative.

All these are ordinary full integrals at the fixed classical stage.
For the Bregman term, Taylor's theorem and the fixed global derivatives
of U give an O_j(|w|^2) bound at small marks. Averaging rho_e against
the full p_a is P_ag/g, uniformly bounded. At large physical marks
boundedness of Phi and NLA12 give the same complete domination as GSL5.
No shear moment or uniform classical derivative estimate is introduced.

## 3. A changed-ground unshifted term is still paid natively

Split H_e^i=f_i+(H_e^i-f_i) in the linear term of GBC4. The exact product
identity for a frozen signed even b is

    rho_e L_b^(g_e)f
       =rho_e L_b^g f+Gamma_b^g(rho_e,f),            (GBC5)
    Gamma_b^g(rho,f)
       =int b(w)g(v+w)/g(v)
                    [rho(v+w)-rho(v)][f(v+w)-f(v)]nu(dw).

Indeed expand L_b^g(rho f) in two ways; L_b^g rho=rho
[L_b g_e/g_e-L_bg/g]. This identity includes the original drift.

Uniformly in the original sender, the full stable shear average obeys

    int p_a(e)|rho_e(v+w)-rho_e(v)|de
                       <=C_A min(|w|,1).           (GBC6)

For |w|<=1, use |grad rho_e|<=C rho_e and integrate the line segment
between v and v+w, then use P_ag/g<=C_A at every intermediate point.
For larger marks use the sum of the two positive ground averages.

Since |b_e|<=2Lambda and q>=lambda, Cauchy--Schwarz in the complete
physical mark measure gives, even though b_e and Phi'(H_e) depend on e,

    int p_a(e) |Phi'(H_e) Gamma_(b_e)^g(rho_e,f_i)|de
                         <=C_(A,Phi) sqrt(Gamma_Q F).          (GBC7)

The second factor is the square root of
int min(|w|,1)^2 q g(v+w)/g(v)nu(dw), uniformly bounded by the
small relative-ground and full large-rate estimates. Thus GBC7 keeps
both the full physical tail and the canonical native ground.

The first term in GBC5 is bounded after averaging e by
C_(A,Phi) A_gF. Integrating source, physical time and anchor T, with
the same bounded clock, now yields

    |A_(a,Phi)|<=C_(A,Phi)
                   [d_src+sqrt(M_src d_src)],                  (GBC8)

where A_(a,Phi) is the complete integral of
rho_e Phi'(H_e^i)L_(b_e)^(g_e)f_i on those actual source descendants.
The square-root term follows from GBC2 and Cauchy--Schwarz in that
finite source/time measure. The original source multiplicity is paid
through d_src, not replaced by an uncounted occupation bound.

No regularity of F beyond its actual full centered work and bracket is
needed. GBC5 defines its changed-ground generator almost everywhere in
the actual source-descendant measure. Both terms on its right have the
just-proved absolute integrability.

## 4. Complete Bregman ledger

Use the full reference p_a(e), fixed a>0, and the actual later sources
of GSL. Define the endpoint terms

    E_(a,Phi)=sum_i int B_i (1/L)int_J dT int p_a(e)de
                     E_(s,x,v) c_s(T) W_e^i(T,Z_T),
    B_(a,Phi)=sum_i int B_i (1/L)int_J dT int p_a(e)de
                                         W_e^i(s,x,v).

Since Phi(h)<=h, GSL19--20 give

    E_(a,Phi)<=C_A(1+a/L)d_src.                     (GBC9)

The exact GSL22 source kernel is unchanged. At its common phase/time
output, convexity gives
Phi(h_0)+Phi(h_1)>=2Phi(1/2). Hence

    B_(a,Phi)>=c_(a,Phi):=2Phi(1/2)c_a>0.           (GBC10)

Define the complete remaining linear defect and positive dissipation

    D_(a,Phi)=sum_i int B_i (1/L)int_J dT int p_a(e)de
       E_(s,x,v) int_s^T c_s(r) rho_e Phi'(H_e^i)
                         L_(b_e)^(g_e)(H_e^i-f_i)(r,Z_r)dr,

    V_(a,Phi)=sum_i int B_i (1/L)int_J dT int p_a(e)de
       E_(s,x,v) int_s^T c_s(r)rho_e
                              B_(q,g_e)^Phi(H_e^i)(r,Z_r)dr>=0.

Let P_(a,Phi) be the same integral of
c_s(R_e^q+C_0)W_e^i, also nonnegative. Dynkin gives exactly

    E_(a,Phi)-B_(a,Phi)
             =A_(a,Phi)+D_(a,Phi)+V_(a,Phi)+P_(a,Phi).          (GBC11)

Thus the positive actual-row Bregman cost is retained in the finite
native inequality

    c_(a,Phi)+V_(a,Phi)
       <=C_(A,Phi,L)[d_src+sqrt(M_src d_src)]-D_(a,Phi).        (GBC12)

For Phi(y)=y^2, B_(q,g_e)^Phi(H) is exactly the full jump-square
density of the sheared H against the positive actual original row q
and the shifted ground g_e. Its positive coefficient in GBC12 is one.

A bound of the form

    -D_(a,Phi)<=epsilon V_(a,Phi)+omega(d_src),
    epsilon<1,          omega(d)->0,                         (GBC13)

for this SAME actual source-descendant measure would contradict GBC12
along a native failure sequence. GBC13 is the explicit remaining
absorption obligation. This note does not establish it.

## 5. Exact e/-e pairing retains a changed occupation

The following identity clarifies a tempting symmetry argument, using
the linear harmonic errors. Fix r,T, set S_e z=(x-(T-r)e,v+e), and put

    delta_e^i(z)=rho_e(v)h_i(r,S_e z)-h_i(r,z),
    J_e^i=L_(q-q_e)^g delta_e^i,
    R_e^b=L_(b_e)g_e/g_e-L_(b_e)g/g.

At z'=S_e z one has exactly

    b_-e(z')=-b_e(z),
    delta_-e^i(z')=-delta_e^i(z)/rho_e(v),
    J_-e^i(z')=rho_e(v)^(-1)
                                  [J_e^i(z)-delta_e^i(z)R_e^b(z)].
                                                               (GBC14)

For the last equality multiply the natural generators by their grounds:
the original full paired convolution of g delta is invariant under the
phase translation, while the two normalizing potentials differ by R_e^b.
GSL's frozen-row proof gives |R_e^b|<=C min(|e|,1), since b_e remains
an even bounded signed multiplier.

Let Omega_i be the ACTUAL finite phase occupation at this r,T, obtained
by integrating sources s<=r with the positive GSL clock. Define

    Omega_tilde_(i,e)(dz)
                 =rho_e(v)^(-1) (S_-e)_#Omega_i(dz).            (GBC15)

Because p_a is even, changing variables in the second member of the
e/-e pair yields the exact formula

    int p_a(e) int J_e^i dOmega_i de
       =(1/2)int p_a(e)
          {int J_e^i d(Omega_i+Omega_tilde_(i,e))
                -int delta_e^i R_e^b dOmega_tilde_(i,e)}de.     (GBC16)

This principal product ADDS with the weighted sheared occupation; it
does not cancel. Its averaged mass is finite, since at z'=S_e z the
weight rho_e(v)^(-1) is g(v'-e)/g(v'), whose p_a average is g_a/g.
The reaction term is also absolutely integrable after the full e average
by boundedness of h_i, GSL18 and GBC14.

For GSL's actual Bellman-subtracted increment Delta_e^i, write
epsilon_i=f_i-h_i=(1-2i)(F-U). The exact relation is instead

    rho_e(v) Delta_-e^i(S_e z)
       =-Delta_e^i(z)-epsilon_i(z)-rho_e(v)epsilon_i(S_e z).    (GBC17)

The extra gap values have not disappeared. Their generator actions
cannot be deleted merely because F-U is small on the ordinary native
law. In particular neither GBC16 nor GBC17 equates a sheared occupation
with the original one, or supplies the sign required in GBC13.

## Sources, audit scope and next action

- GSL v1, `03a0b2b480ae49193e12665f8cb1baeb61fc7044`, and root audit
  `../audits/root_audit_ground_conjugated_shear_defect.md`,
  `d788985cb6cf7b6304a5855c1c47ba1e9b29ac6c`: full source chronology,
  ground commutator, terminal time average and source overlap floor.
- NGB v2, `../../2026-11-13-continuation/notes/natural_bellman_envelope_and_linear_recent_fidelity.md`,
  `2c07b3240b5265ba83bfe59e03f373e114d57ef8`: fixed-stage square
  identities, actual full bracket and locally uniform Bellman limit.
- NLA v2, `a0b78dd9cf86ae5c47327a3028c7754b878fd8e9`, and SVS,
  `9dce9829c633bccbe2fe62fb62fa0976eafd9fa4`: unchanged classical
  harmonic value, full natural tails and positive stable ground average.

The concrete next test is GBC13 with the quadratic Phi, retaining the
positive full physical-mark square and the literal source-descendant
occupation. A pointwise sign of the coefficient-difference current
has not been inferred from convexity. No Bellman radius is renewed,
and no projected or independent-initial-velocity law replaces Q.

Fixed window: 2026-11-15 14:37:22 UTC through
2026-11-16 00:37:22 UTC. The unrestricted target remains unresolved.
