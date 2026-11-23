# A joint-gray zero face with a negative complete current for every free row

Date: 22 November 2026. Author: /root/proof_challenge.
Identifier: **JZF35**.
Status: proved instantaneous auxiliary obstruction; independent audit
requested. This is NOT a native-history or target counterexample.

## 1. Scope, provenance and conclusion

The construction implements the root agent's proposed implicit
gray-height calibration. It uses JCL35
c3aaaaf860bce0fd447a14af6e8a5dca8e0a2e58 and the fully audited
tilted-observer calibration TSL35
655b82ee1bb8f417c61dbd4fc0791d13c7cedf3b.
The legal capped time jet and full receiving-tail cutoff below are
part of the construction, rather than implicit extensions.

Fix a nontrivial row interval [a,b], 0<a<b, an order 0<sigma<2,
dimension d=1 and a sufficiently small reserve
0<delta_s<min(a,(b-a)/4). There exist a finite prior supported at
distinct points (x_l,0), one positive definite phase Gaussian,
smooth bounded complementary caps f_i in [0,H], and a smooth
original increment-even row k strictly inside [a,b], such that at
calendar zero:

* max(f_0,f_1)=H and (Y+L_k)f_i<=0 globally;
* a canonical widened row has
  (Y+L_qref)f_i+delta_s J_i<=0 globally;
* the JCL signed functional F_R is EXACTLY zero;
* its complete instantaneous physical current, including the
  ORIGINAL material derivatives and the true gray baseline, is
  strictly negative for EVERY row q in [a,b].

The Gaussian is fixed in time for this test; there is no covariance
copy term. The caps have a legal smooth extension on a positive
time interval and a common exterior plateau. A bounded continuous
source bound on that interval exists, but is stage-dependent.
The initial gray height has a strictly positive fraction of order
H/R on the finite source population. It is not bounded independently
of H. Native zero-birth or uniformly bounded-height entrance is
therefore explicitly absent.

The conclusion rules out an unconditional positive/current-preserving
zero-face principle based only on the abstract instantaneous capped
source and free-row optimization. It does not rule out a propagation
estimate using the actual low-gray native history.

## 2. A finite negative passive sqrt calibration

Here is a direct version of the TSL input for the sqrt entropy.
On a spatial circle take the two color densities

    mu_0=1+eta cos x,  mu_1=1-eta cos x,

and source row values

    k_0=lambda_0(1-eta cos x)/(1+eta cos x),
    k_1=lambda_0(1+eta cos x)/(1-eta cos x).

Choose lambda_0 in the interior of [a+delta_s,b-delta_s] and
eta>0 small enough to keep every row there. The two source feature
vectors are (1,ell) and (ell,1), where ell=exp(-B), B>0 fixed.

Use the positive phase Gaussian K(x,v)=g_1(v)g_1(x-v).
After velocity integration its source observation is scalar Gaussian
smoothing in x. Put

    P=2(1+ell),  zeta=(1-ell)/(2(1+ell)),
    e=eta exp(-1/2),  pi=1/2+zeta e cos x,
    f(pi)=2 sqrt(pi(1-pi)).

The marked contrast is reversed. If L_sigma cos x=-c_sigma cos x,
the actual passive sqrt current per period is

    J_per=P lambda_0 c_sigma zeta^2 e^2
                             int f''(pi) sin^2 x dx <0.      (Z1)

This is the same tilted full-mark calculation as TSL, now with
the explicitly strictly concave sqrt shape. No coefficient is
refitted after observation.

Approximate each density by disjoint interlaced atoms, truncate to
many periods, and normalize. The bounded posterior band gives
bounded Euler tests and uniformly bounded derivatives of their
Gaussian backprojections. Their full paired stable integrands are
dominated by C min(|w|^2,1). The finite-prior and truncation passage
therefore preserves a strictly negative value, as in TSL's complete
finite-common-row passage.

Fix such a finite probability prior mu, its assigned colors i_l,
and source row values k_l in [a+delta_s,b-delta_s], with

    J_0 < -j_* <0.                                          (Z2)

All spatial source coordinates are distinct. A smooth scalar
k(x) in this interior interval can interpolate these finitely many
values. It defines one ORIGINAL row, independent of v,w.

## 3. The implicit source-height fixed point

Let beta=B/H. For a candidate vector of nonnegative dimensionless
source heights delta_l, assign at source l the feature values
(exp(-delta_l),ell) in its own and opposite color. Compute the
actual observed arrays, their old decision

    theta(y)=(1/2)log(a_1(y)/a_0(y)),

and phi_0=K^*exp(theta), phi_1=K^*exp(-theta).
These are one common old decision and its two backprojections.

For color i and any phase z, consider

    C_i(z,delta)
      =exp(-delta)[phi_i(z)+R]+ell phi_(1-i)(z)
                    -2 sqrt(ell) exp(-delta/2)-R.             (Z3)

This is EXACTLY JCL's C_z(f_i,H) with beta f_i=delta.
At delta=0,

    C_i(z,0)=phi_i+ell phi_(1-i)-2 sqrt(ell)>=0.

The inequality follows pointwise before backprojection by
AM--GM. It is strict for the present finite two-color population:
its observed decision lies strictly between the two pure-color
endpoints everywhere, and the Gaussian is strictly positive.
At delta=B, C_i is negative once R is large enough depending on B.
Also

    -partial_delta C_i
      =exp(-delta)[phi_i+R-sqrt(ell)exp(delta/2)]>0.           (Z4)

Thus there is a unique root delta_i(z) in (0,B).
Uniform boundedness of phi gives delta_i(z)<=C_B/R for large R.

The finite map delta_l -> delta_(i_l)(x_l,0) is a contraction for
large R. Indeed changing the source heights by at most e changes
each observed array multiplicatively by factors between exp(-e)
and exp(e). Hence |Delta theta|<=e and |Delta phi_i|<=C_B e.
On the root range, the denominator in Z4 is at least R/2.
The root map therefore has Lipschitz constant C_B/R.
Choose R so this is below 1/2 and apply the contraction theorem
on [0,C_B/R]^N, enlarging the fixed constant if needed.

Fix this self-consistent source vector and its decision. The roots
delta_i(z) now define smooth functions on all phase space. On each
compact they have a strictly positive lower bound. The uniform
backprojection derivative bounds also imply, for fixed m,

    ||delta_i-C_i(.,0)/R||_(C_v^m)<=C_(B,m)/R^2,              (Z5)

and phi_i differs from the zero-height reference calibration by
O(1/R) in those same norms. We use m=2 and the bounded zeroth norm.

## 4. The uncut fibre calculation and its sign

Initially, along every own-color source velocity fibre, set

    f_i(z)=delta_i(z)/beta,  f_(1-i)(z)=H.

Then Psi(z)=C_i(z,delta_i(z))=0 along that WHOLE fibre.
In particular F_R=int Psi dmu=0; this is the Euler identity for
the homogeneous prior functional, including the true baseline.

Write b_i=partial_(f_i) C_z at the source. Exactly,

    b_i=-beta exp(-delta_i)
               [phi_i+R-sqrt(ell)exp(delta_i/2)].

Consequently, using Z5 and the actual fixed point,

    b_i delta_w^2 f_i
       =-delta_w^2 C_i^0(z,0)
                    +O(1/R) min(|w|^2,1),                   (Z6)

uniformly over the finitely many source atoms. C_i^0 denotes the
zero-height reference calibration. The inactive field is constant H
along the fibre and has zero paired increment.

After integration against the ORIGINAL k_l and the full stable
measure, Z2 and Z6 give

    int mu int k sum_i b_i delta_w^2 f_i nu/2
                            =-J_0+O(1/R)>j_*/2.             (Z7)

At this stage A=delta_w^2 Psi=0 for every mark. Thus q cannot change
the raw current at all, while the original material/source-completion
subtraction has the strictly adverse sign in Z7.

This is not a substitution of q for k.

## 5. Full-phase compactification and a legal source jet

The uncut root may tend to zero at distant velocities, so one must
not silently extend the time jet uniformly. The following cutoff
also supplies a common exterior plateau.

Choose smooth, disjoint spatial cutoffs chi_i, equal to one near
all own source atoms and with chi_0 chi_1=0. Choose a smooth radial
velocity cutoff zeta_V, equal to one on |v|<=V, strictly positive
inside |v|<2V, and zero for |v|>=2V. Put

    h_i(x,v)=H-zeta_V(v)[H-delta_i(x,v)/beta],
    f_i^0=H(1-chi_i(x))+chi_i(x) h_i(x,v).                   (Z8)

Take R large enough that delta_i/beta<=H/2. These are smooth caps,
max(f_0^0,f_1^0)=H, and both equal H outside one compact phase box.
At every source, its feature vector and hence the fixed decision
are unchanged. For every source receiver with |w|<=V, Psi is still
exactly zero. The source Euler identity still gives F_R=0.

For |w|>V, both |Psi| and |b_i|H are bounded by C_B R.
Therefore compactification changes Z7, and adds the raw q A current,
by at most

    C_(B,a,b,mu,K) R V^(-sigma),                              (Z9)

uniformly for EVERY q in [a,b]. Choose V after R so this is below
j_*/8. The complete current remains strictly negative for all q.

It remains to realize the material derivative legally. At |v|=2V,
h_i=H is a global maximum and

    L_1 h_i<0,

strictly, because zeta_V[H-delta_i/beta] is positive on the interior.
On the compact spatial support under consideration this negativity
is uniform in a neighborhood of the boundary sphere, by continuity.
Choose a smooth velocity cutoff psi_V equal to one on |v|<=V
and everywhere that L_1 h_i may be positive, and zero near and
outside |v|=2V, with its transition contained in that strictly
negative collar.

Prescribe

    Y f_i|_(t=0)=-chi_i psi_V L_k h_i.                        (Z10)

Then, globally,

    (Y+L_k) f_i|_(t=0)
            =chi_i(1-psi_V)L_k h_i<=0.                       (Z11)

At the source atoms psi_V=1, so Z10 is exactly the original material
derivative used in Z7. Where the jet is nonzero, h_i stays in a
fixed strictly interior subinterval of (0,H). Its minimum there
is positive by compactness and strict positivity of the root.

A concrete legal extension is, with y=x-tv,

    f_i(t,x,v)=H(1-chi_i(y))
       +chi_i(y)[h_i(y,v)-t psi_V(v)L_(k(y)) h_i(y,v)].         (Z12)

For all sufficiently small positive t it remains in [0,H],
keeps max(f_0,f_1)=H, and has a common exterior plateau.
Its source at calendar zero is exactly Z11.
A finite stage-dependent continuous upper source bound exists on
this short interval. No structural bound on a fixed native horizon
is claimed.

Since k lies delta_s inside [a,b], the canonical full row q_ref,
choosing a on positive active-height paired curvature and b on
negative curvature, satisfies for the ACTIVE cap

    (L_qref-L_k)f_i<=-delta_s J_i.

Together with Z11 this gives its required source inequality. For an
INACTIVE cap at its global maximum H, use instead Yf_i=0 and the
nonpositive paired increments: q_ref>=a>=delta_s directly gives
L_qref f_i+delta_s J_i<=0. No difference-of-rows inequality for an
arbitrary inactive cap is needed. This proves the announced
full-tail constrained feasibility at the tested instant. For a literal SLO annulus,
replacing q_ref by a outside a sufficiently large finite annulus
costs the stated fixed-stage small/core and outer-tail errors;
any prescribed positive slack absorbs them.

## 6. The exact complete-current obstruction

For the fixed Gaussian and finite prior, the full instantaneous
physical derivative is

    J_complete(q)
       =int mu int [q delta_w^2 Psi
                         -k sum_i b_i delta_w^2 f_i]nu/2.    (Z13)

The transport drift vanishes at the prior's v=0 points, the actual
field material derivatives are Z10, and differentiation of the
optimal observed decision contributes zero by its Euler condition.
The true baseline and gray correction are included in Psi and b_i.

With the choices above,

    F_R(0)=0,   J_complete(q)<-j_*/4
                      for every allowed q.                 (Z14)

Thus even unrestricted instantaneous row optimization cannot
produce a nonnegative complete current at this abstract zero face.
The same assertion includes the height-feasible subset and finite
annular realizations.

There is no contradiction with native progress. At the finite
source atoms, delta_l is strictly positive of order 1/R, so the
initial gray height f_(i_l)=H delta_l/B is a positive fraction
of H. At fixed R it diverges with H. The native construction has
zero or uniformly bounded own entrance heights and an accumulated
structural source budget; this calibration has neither premise.
It identifies a gray-history reserve that any closing propagation
inequality must retain.

All content was preserved through the GitHub blob API during the
observed execution-environment outage. No local save, branch update,
or target counterexample is claimed.
