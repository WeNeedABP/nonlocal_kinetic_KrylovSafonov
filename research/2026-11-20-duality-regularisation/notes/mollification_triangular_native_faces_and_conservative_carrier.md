# The triangular native rectangle has no unpaid physical face

Date: 20 November 2026. Author: `/root/kinetic_mollification`.
Identifier: **TNF34**.
Status: exact conservative-carrier implementation, positive-age legality,
and payment of the native fine, time-weight and terminal faces for TQB.
The genuine residual tail remains an interior obligation. This note is
not a resolution of the unrestricted target.

Complete sources read: TQB34,
`root_triangular_quadratic_balance_and_inner_absorption.md`,
**c3d2ed820c3360dcb24e187763db23c14d3377d8**; QFF34,
**949ea65754b77b3dd9e5481fa1a77b6ed45585e1**; TDP34,
**301a78ee51cf9631920dd14fe1927989dab99e2d**; FFD34 and its audit;
the full original ODP32 source
**9edd85a43b8cd33bbb186cfeefc1c6de509875ac** and audit
**4d77393a6e47ee354cca60ccb995266238744f68**; and full ZDH32 source
**5fcd0ff1ad0dec78abb7b96852d4e9f9d7622c78** and audit
**f0bdedf6d0fd5249df991880470d19b92fd414cc**. PCA34 v2 was also read
for its distinction between conservative passive and live feature laws.

The lower independent-kernel bound below uses exactly the autonomous
Hou--Zhang profile already checked in SKR/TDP. No original transition
density, velocity moment of order one, or new feedback optimization is
assumed.

## 1. Keep one actual conservative passive law

At every fixed native alpha and classical stage j, take the actual
ODP law, with its deterministic marginal feedback flow already frozen.
Its full row is even and lies in the fixed interval

    ell=lambda/2 <= q_j(t,z,w) <= U=Lambda+lambda/2. (N1)

It is realized by a full constant-ell kinetic stable baseline and
finitely many annular proposals accepted using a Borel state rule.
The rule has the same already-declared exterior extension for both
initial labels. Continue this genuine law conservatively after the
source-box stop. Equivalently one may use ODP's permitted common
state cutoff and the baseline outside; the choice is made once, and
the live law before the true stop is unchanged.

Let the original two anchor masses be `p_i>=p_*>0`, `p_0+p_1=1`,
with anchors in a fixed structural compact. Set

    mu_i^j(t)=Law(Z_t; I=i),    mu^j=mu_0^j+mu_1^j. (N2)

The immutable label I is only an analysis label, not an argument of
the acceptance rule. Thus the two conservative populations satisfy

    T mu_i^j=L_(q_j)^*mu_i^j                       (N3)

in the original weak sense on the full phase space. There is NO
physical source, birth, killing or removal term in N3. TQB applies
with its lower and upper parameters replaced by `ell,U`; they remain
structural parameters allowed by the target reduction.

This is the same conservative organization used in PCA. We have not
claimed that a law selected for a different posterior optimizes the
triangular current. TQB requires only N3, so no such gain is used.

The native fields are used only while the actual path is live. Their
honest stopped budget and exit estimate are

    E H_I(t wedge tau_j,Z_(t wedge tau_j))<=A t+o_j(1),
    P(tau_j<=T)<=e_j^exit ->0,                     (N4)

for the fixed native horizon `0<T<=1/2`, after the declared fixed-alpha
classical limit. The literal exit height is retained in the first
statement; no value outside the box is set to zero. In the sequel fix
`T=1/4`. Increasing T beyond the proved native horizon is unnecessary.

## 2. Positive-age entropy legality without a first velocity moment

This section removes a possible full-space boundary ambiguity in this
particular conservative application of TQB. Fix `0<e<H<infinity`.
For the TDP triangular kernel, evenness and TDP's relative derivatives
give

    ||delta_(0,w)^2 K_h||_1
       <=C min(1,h^(-2/sigma)|w|^2).

Therefore, for every finite positive measure mu and every even source
row bounded by U,

    ||K_h*L_q^*mu||_1
       <=C h^(-1) mass(mu),                        (N5)

where the left side is the actual row integral of the receiving kernel
second differences. No derivative of q and no density of mu occurs.
TDP also gives the L1 commutator representative

    [v.grad_x,K_h*]mu=(-b S_0+Ccal_h)(K_h*mu),
    ||[v.grad_x,K_h*]mu||_1<=C h^(-1)mass(mu).      (N6)

Use the volume-preserving physical flight map
`F_t(x,v)=(x+t v,v)`. In these output coordinates the weak equation
for `a_i=K_h*mu_i` becomes

    partial_t[a_i(t,F_t z)]
       ={K_h L_q^*mu_i+[v.grad_x,K_h*]mu_i}(t,F_t z).
                                                            (N7)

The right side belongs to L1 in phase and is bounded on every such
positive-age rectangle. Hence the regularized populations are
absolutely continuous into L1 in these coordinates. One may derive
N7 first on compact tests and pass by N5--6; the identified
commutator, not an assumed integral of `|v||grad_x K_h|`, supplies
the limiting full-space term. The same argument gives L1 absolute
continuity in h from `partial_h K_h=Acal_h K_h`.

The quadratic perspective `M(a_0,a_1)=a_0a_1/(a_0+a_1)` has first
variations in [0,1] and is globally one-Lipschitz for the sum L1 norm.
The regularized densities are strictly positive when the corresponding
cohort mass is positive. The chain rule in N7 is therefore legitimate;
invariance under F_t removes the integrated transport exactly.
There is no discarded physical spatial boundary current.

The remaining integrations by parts in TQB are also legal at positive
age. In fact `|D_v pi|<=C h^(-1/sigma)` and
`|D_v^2 pi|<=C h^(-2/sigma)`, while every finite small-flux matrix is
integrable with total norm at most `C Z_R mass(mu)`. Output cutoffs
then vanish against these L1 matrices. The common stable actions are
finite by `|Delta_w pi|<=C min(1,h^(-1/sigma)|w|)`, and the physical
tail has its genuine finite rate at every fixed `R>0`. These bounds
justify the ordinary signed equality at each fixed e, kappa and j,
including all `0<sigma<2`. No generic unsmoothed phase regularity is
inferred.

## 3. A uniform early-time physical compact

Evenness makes the velocity process, truncated to jumps of size at
most V, a compensated martingale with quadratic variation at most
`C t V^(2-sigma)`. Jumps larger than V have expected count at most
`C t V^(-sigma)`. The standard union split and the L2 maximal
inequality consequently give, uniformly in j and either initial
anchor,

    P(sup_(s<=t)|V_s-V_0|>C_d V)<=C t V^(-sigma).  (N8)

This elementary proof uses a second moment only AFTER truncation.
It is valid when the full velocity law has no first moment. Its
constants depend only on the upper row and dimension/order.

Choose one fixed sufficiently large V and then a fixed `H_0<=T`
so that the right side of N8 is at most 1/2 for `t<=H_0`. Since

    X_t=X_0+t V_0+int_0^t(V_s-V_0)ds,

one structural phase compact `C_*` satisfies

    mu_i^j(t)(C_*)>=p_i/2>=p_*/2,
    0<=t<=H_0.                                    (N9)

This uses the actual conservative cohorts and not a newly sampled
or conditioned endpoint. No own-height estimate is needed for N9.

## 4. Polynomial coarse positivity beats the physical terminal face

For every fixed phase compact D there is `c_D>0` such that the
triangular observer satisfies

    inf_(z in D) K_H(z)>=c_D H^N,
    N=d+2sigma+2,     0<H<=H_0<=1.                (N10)

Here is the quantitative verification. TDP factors K_H as `F_H*P_H`,
where F_H is a sheared constant-amplitude kinetic stable kernel at
time H/4. The scaled residual law `S_H^(-1)P_H` is independent of H,
so a fixed normalized ball has at least half its mass. On this ball
and z in D, the normalized argument of F_H is at most
`C H^(-1-1/sigma)`. The autonomous lower profile used in SKR is at
least `c(1+|Z|)^(-2(d+sigma))`. Including the Jacobian
`H^[-d(1+2/sigma)]` gives the exponent

    2(d+sigma)(1+1/sigma)-d(1+2/sigma)
       =d+2sigma+2.

Integrating over that fixed-mass residual ball proves N10. This is
a deliberately coarse lower bound; its polynomial character is what
will be needed.

Fix any output ball B of positive volume. By N9--10, at age H each
colour density on B is at least `c H^N p_*/2`. Since
`xy/(x+y)>=min(x,y)/2`, there is one structural `c_*>0` with

    M^j(t,H)>=c_* H^N,       0<=t<=H.             (N11)

Choose `eta=1/32`, `gamma=eta/H`, and `psi(t)=exp(-gamma t)`.
Then the TQB coarse face has the uniform lower bound

    Coarse^j=int_0^T psi M^j(t,H)dt
       >=c_* exp(-eta) H^(N+1)=:c_H>0.            (N12)

For `0<delta<=1/2`, age monotonicity and total cohort mass one give

    int_e^H w(h)M^j(t,h)dh
       <=[H/(1-delta)]M^j(t,H),
    M^j(t,h)<=1/4.                                (N13)

Consequently the actual time-weight debit is paid by coarse overlap:

    -int_0^T int_e^H psi'(t)w(h)M^j(t,h)dhdt
       <=[eta/(1-delta)]Coarse^j<=Coarse^j/16.     (N14)

The full terminal face obeys

    Terminal^j<=[H/(4(1-delta))]exp(-eta T/H)
       <=(H/2)exp(-eta T/H).                      (N15)

Choose H small enough, BEFORE any native limit, that this last
quantity is at most `c_H/32`. Such a structural choice exists by
N12: an exponential in `-1/H` beats its fixed polynomial. This keeps
the native physical horizon exactly `T=1/4`; it does not extrapolate
the height budget to a long physical interval. The initial age face
is nonnegative and retains its favourable sign.

## 5. The fine face on the full conservative carrier

QFF gives the native fine estimate on the live cohorts. Removing the
live restriction changes the two populations by total variation at
most `P(tau_j<=T)`. The one-Lipschitz property of M and contraction
under the common K_h therefore give on the conservative populations

    M^j(t,e_m)<=C_T/m+C exp(-c_B m)+o_j(1)+e_j^exit,
    e_m=exp(-Bm),   B>8sigma+2,                    (N16)

for `alpha m<=1/16`. The error includes the ACTUAL exited population,
not a fictitious zero receiving feature.

Take

    L=log(1/alpha),  m=log L,
    e_alpha=L^(-B),
    delta_alpha=c_w log(m)/m,   0<c_w B<1.         (N17)

Then `w(e_alpha)=m^(c_w B+o(1))` and the weighted fine face tends to
zero, with j sent to infinity FIRST at every fixed alpha and positive
fine age. All coefficients multiplying the true exit error are finite
at that first limit. The passive TQB rectangle needs no inverse-height
power parameter for this face; one may keep the existing FFD height
power diagonal if another exact source estimate uses it.

Choose the algebraic split parameter `kappa_alpha` after delta_alpha
to satisfy TQB10, for example a sufficiently small structural multiple
of `delta_alpha^(1/(4-2sigma))`. No physical time or height derivative
of this split is taken in TQB: it is used only to decompose the
original generator at each h.

## 6. The exact remaining tail criterion

Apply TQB11 with N3, so its Source term is zero, and use N14--15.
The unspent positive actions, age bulk and initial face remain on
the left. Dropping only those nonnegative terms gives

    (7/16)Coarse^j
       <=Fine^j+Terminal^j
                   -int_0^T int_e^H psi(t)w(h)Tail^j(t,h)dhdt.
                                                            (N18)

The actual residual tail is the same full positive physical kernel
used in TQB, with `R=kappa_alpha h^(1/sigma)`; its TESTED action
is signed. At every finite parameter tuple this integral is an
ordinary finite integral because its rate is finite and the two
first variations lie in [0,1].

In particular the unchanged native failure sequence, if it exists,
necessarily satisfies

    liminf_(alpha->0) liminf_j
      [-int_0^T int_(e_alpha)^H psi w Tail^j dhdt]
                                                 >=c_H/4>0. (N19)

The conservative continuation has therefore removed no genuine cost:
it places exits in the already paid native fine approximation while
making the physical forward equation source-free. The terminal and
time-weight faces have been paid quantitatively, and the initial face
is favourable. A strict smaller upper bound for N19 on this SAME law
would close this particular native contradiction. No such bound is
proved here. The residual signed tail, with its original coefficient
and observation, is the remaining interior mathematical task.
