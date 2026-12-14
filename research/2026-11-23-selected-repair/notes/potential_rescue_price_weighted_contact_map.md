# Reconstructed rescue: price-weighted contact map and source transfer

Date: 23 November 2026 UTC. Original result: `/root/established_results`.
Reconstruction: `/root/repository_history`.
Identifier: **CTP37-R**.
Status: complete reconstructed proof after executor loss. The original
CTP37 source was `c6b8dca51a30f7fe125a7f06ea27cfee118b6c7e`, with exact
reviews including `7fda1a23f1af4b9c46f8d289ed15ce10fba62522` and
`a6e6c13debf3e49b60d540ff2d8ea980e05d739c`. Those full source/audit
bytes were compacted out of the available contexts before the executor
failed. THIS IS A NEW VERSION, not exact recovery and not an automatic
inheritance of an earlier exact-version audit.

## 1. One original law, one old Euler conditional

Use the original VSL37 law and native fields, source
`potential_powered_cap_source_law_and_chain_birth.md`,
`2e9f66627ea66e4c359768e9340fdaa44491b746`, audited at
`a82520906316c53dc24b79808e63cf842ae925ea`. Fix a classical native
stage, a positive elapsed-time band and a positive observer-age band
before p. Work in a single common terminal free-coordinate chart.
Its physical increment map and material derivative remain the true
ones; no independent spatial Hessian estimate is assumed.

For one slot let `v=u^alpha`, with u in [0,1], alpha fixed and large
enough for NPP37. Put `m=2/p`, `eps=p/(2-p)`, `Gamma=p Sigma`, and

    P=K*mu, A=K*(v^m mu), R=A/P, B=K*(R^(p-1)),
    pi=2v^(m-1)B,
    rho_z(dy)=K(y-z)R(y)^(p-1)dy/B(z).                  (T1)

These are the OLD power-law material price and its true analytic
conditional. They are not the Moreau optimizer or an independent
Gaussian posterior. The zero-feature source has zero pi.

NPP37, `root_native_polynomial_price_and_true_receiver.md`,
`2bc596e5b06553e3ab1baf0f64a43b0b44d136dd`, audited at
`b43ab0a11e0b2e36db4f191c85d87ea9e53f896c`, and NBO37,
`potential_bounded_negative_power_obstacle_and_price_contact.md`,
`4dbc1d752be9b8ad392dd9168024601c231a18cd`, with joint audit
`980bcbe779c3451a548e81e3970ade7f37f61b3b`, give

    w=B^(-eps), a_p=1+O_stage(p log(e/p)),
    h=a_p w-v>=0 globally,
    int pi h dmu<=C_stage p log(e/p),
    int pi dmu<=2M, int pi u^(-alpha)dmu<=2M.          (T2)

In particular `int_(u<theta) pi<=2M theta^alpha`.
All constants here belong to the fixed declared stage and bands.
The native fields are C1 in phase, with a uniform modulus on each
positive-feature compact; no C2 spatial regularity is inserted.

## 2. Exact Gaussian moment identity and the contact phase

Define, at v(z)>0,

    F_p(z)=z-(2-p)Sigma grad log v(z),
    delta(z)=log[a_p w(z)/v(z)]>=0.                    (T3)

The gradient is the full phase gradient in the declared chart.
The old Gaussian identity is

    B(z+ell)/B(z)
       =E_(rho_z) exp[ell^T Sigma^(-1)(Y-z)/p
                                      -|ell|_(Sigma^(-1))^2/(2p)]. (T4)

The GLOBAL obstacle in T2 gives

    log[B(z+ell)/B(z)]
       <=[delta(z)+log v(z)-log v(z+ell)]/eps          (T5)

whenever the receiving feature is positive. At u(z)>=theta and
sufficiently small fixed ell, positivity follows from the fixed
native C1 modulus. Taylor's theorem with its C1 remainder gives

    |log v(z+ell)-log v(z)-ell.grad log v(z)|
                           <=|ell| omega_theta(|ell|), (T6)

where omega_theta(r)->0. Combine T4-T6, using 1/eps=(2-p)/p:

    log E_rho exp[ell^T Sigma^(-1)(Y-F_p(z))/p]
       <={(2-p)delta(z)+(2-p)|ell|omega_theta(|ell|)
                              +|ell|_(Sigma^(-1))^2/2}/p. (T7)

This is a full-phase moment inequality for the actual rho. The
cancellation defining F_p is exact, including its sign and factor
2-p. There is no assertion that F_p is a physical trajectory.

## 3. Price-weighted concentration

Fix a>0 and theta>0. For each signed coordinate direction e choose
`ell=t Sigma e`, with t>0 small enough that the native neighborhood
is valid and the last two terms in T7 are at most
`t a/(4 sqrt(n))`. This is possible using only omega_theta(r)->0
and the fixed Sigma band. Restrict also to
`delta(z)<=c t a`, with c sufficiently small. Chernoff's inequality
then gives

    rho_z{|Y-F_p(z)|>a}<=C_n exp[-c_(theta,a)/p].      (T8)

The large-delta sources are paid by the actual contact gap: on
u>=theta,

    delta=log(1+h/v)<=h/v<=theta^(-alpha)h,
    int_(u>=theta,delta>d_0) pi
                       <=C_(theta,d_0)p log(e/p).     (T9)

The remaining low-feature sources have the exact bound in T2.
Consequently

    int pi(z)rho_z{|Y-F_p(z)|>a}dmu(z)
       <=2M theta^alpha+C_(theta,a)p log(e/p)
                              +C exp[-c_(theta,a)/p]. (T10)

Let p tend to zero and then theta tend to zero. This proves full
price-weighted concentration at every fixed radius a. On compact
time bands all estimates are uniform and can be integrated in time.
A rate with constants uniform as theta tends to zero is not claimed.

For every bounded uniformly continuous fixed native test T,
T10 also gives

    int pi |E_rho T(Y)-T(F_p(z))|dmu ->0.              (T11)

Split at distance a, use the modulus on its complement, and then
send p to zero and a to zero. This is continuity of a fixed native
test, never continuity of the rough physical row itself.

## 4. The exact base-row feasibility input

Use BPS37,
`challenge_base_posterior_approximate_source_feasibility.md`,
`a9222b89189df8ed8c60e776dec5601e64571eb4`, independently reviewed
in the root's joint BPS/BPR audit
`35e267a082d8bbc284ab5c4d886a125829afe239`.
The original actual row q(z,w) is even and lies in a fixed box.
Its base-posterior average is

    qbar(y,w)=K(q(.,w)mu)(y)/P(y).                     (T12)

BPS retains the actual fixed native fields and proves that qbar is
approximately source feasible at its OWN output y, with uniform
error epsilon_p->0 on the declared bands. It does not assert source
feasibility at an unrelated colored sender. Its all-mark native-jet
modulus uses bounded physical second derivatives and the fixed
phase C1 modulus; the full stable tails are included. Inactive
source constraints remain automatic by VSL's chosen background.

Write the original scalar source margin for slot j as

    S_j(x;r)=Yv_j(x)+L_r v_j(x)+F_force
                                  -delta_v J_j(x)-rho_v B_j^chain(x).

Then the literal BPS conclusion is
`S_j(y;qbar(y,.))>=-epsilon_p` for both slots. All terms refer to
the same actual physical increments; no posterior action or source
law has been substituted.

## 5. Honest transfer goes to the contact phase

For the old Euler conditional of slot i define

    qhat_i(z,w)=E_(rho_(i,z)) qbar(Y,w).                (T13)

This is still even and inside the original row box. Since the source
margin is affine in its row, BPS and T11 transfer it to F_(i,p)(z).
More explicitly the difference between evaluating the fixed native
jets at Y and at F is bounded by their uniform moduli, uniformly
over every row in the box. The physical paired-jet modulus includes
its full stable integral. Hence

    int pi_i(z)[S_j(F_(i,p)(z);qhat_i(z,.))]_-dmu(z)
                                                    ->0. (T14)

The limit follows by first fixing a low-feature cutoff and a spatial
radius, using T10, and then removing those fixed cutoffs. The total
price mass is bounded by 2M. This establishes approximate feasibility
at the CONTACT PHASE, not at the original sender.

## 6. The exact surviving source commutator

For clarity define the following actual fixed-field expression:

    Comm_ij(z)=Yv_j(z)-Yv_j(F)
       +int qhat_i(z,w)[delta_w^2 v_j(z)-delta_w^2 v_j(F)]dm(w)
       -delta_v[J_j(z)-J_j(F)]
       -rho_v[B_j^chain(z)-B_j^chain(F)],
    F=F_(i,p)(z).                                    (T15)

The source forcing is phase independent in the declared setup;
otherwise its exact difference must be included too. There is the
identity

    S_j(z;qhat_i(z,.))=S_j(F;qhat_i(z,.))+Comm_ij(z).   (T16)

No estimate in T10-T14 pays Comm_ij at the sender. F-z can stay
macroscopic even though the conditional output concentrates at F.
In particular a transverse phase gradient can generate contact
displacement while the instantaneous physical gradient is small.
Kinetic material evolution may relate these quantities over time,
but no such history theorem is asserted here.

Later PTO's exact price-output marginal can pay native absolute jets
at the contact/output phase on the same history. It does not replace
the sending price marginal by an unweighted law. The original
source-row commutator, full raw multiplier and every physical tail
therefore remain explicit obligations. This rescue preserves that
boundary and makes no regularity or complete-current claim.
