# Finite original marks and a truncated auxiliary observer

Date: 20 November 2026. Author: `/root/native_challenge`.
Identifier: **FTO34**.
Status: exact finite-mark algebra and a finite-stage observer alternative.
The physical operator and all physical receivers remain unchanged.
No strict history/coarse comparison is claimed.

## 1. One fixed base channel and the full original mark

Let mu be the actual incoming physical carrier, K_C a common observation
channel, and u_i=1+tau h_i>=1 bounded at the present finite stage.
Write F(u)=u^(-p), p>0,

    a_i=K_C(F(u_i)mu), e=sqrt(a0 a1), E_C=int e,
    T_i=e/(2a_i), J_C(u)=E_C.

All arguments below also hold for a nonnegative increasing, concave,
degree-one overlap with its positive first variations. Hellinger is
the application considered here. Keep the exact derivative

    D_C(u;m-u)=-p sum_i int [F(u_i)/u_i]
                                      (m_i-u_i)K_C^*T_i dmu.

For an ORIGINAL mark Q let P_(z,Q)(dw) be the physical endpoint row,
z+w shorthand for the actual velocity-only update, and

    m_i(z,Q)=int u_i(z+w)P_(z,Q)(dw),
    n_i^post(y)=int mu(dz)int P_(z,Q)(dw)
                                 F(u_i(z+w))K_C(y,z+w).

The future observer C is fixed on this fibre and excludes the inserted
mark. The height at the receiver and the receiver's physical position
are both retained. Set E_post=H(n^post).

Euler homogeneity gives the exact formula

    D_C(u;m-u)=p E_C-p W_C(Q),
    W_C(Q)=sum_i int [F(u_i)/u_i]m_i K_C^*T_i dmu>=0.  (FTO1)

It follows immediately that

    E_post-E_C >= D_C(u;m-u)-(p+1)E_C.                (FTO2)

This bound does not use a Gaussian approximation, a coefficient row
comparison, or the joint height convexity theorem. It simply retains
the exact signed physical mean while paying a finite relative overlap
loss. Its usefulness is restricted to a finite-rate mark region.

## 2. An original common Gaussian subchannel

Suppose the certified endpoint lower bound gives, uniformly in every
incoming row on a declared mark region,

    P_(z,Q)=c_* G_Q+(1-c_*)R_(z,Q),  0<c_*<=1,         (FTO3)

where G_Q is a common centered Gaussian law and R is a probability law.
If the original rows and G_Q are even, R is even as well. This is a
positive decomposition of the unchanged original row, not replacement
of that row by G_Q. For example a lower tilt a_- and transported
variance theta in [c_-Q,c_+Q] permit the common covariance c_-Q I
with c_* no larger than a_-(c_-/c_+)^(d/2).

Let E_G and E_R denote the two genuine post-jump feature overlaps under
these branches and the SAME base observer K_C. Concavity plus homogeneity
gives

    E_post>=c_* E_G+(1-c_*)E_R.                       (FTO4)

Linearity of the original receiving mean gives the corresponding exact
decomposition of D_C. Thus, with

    A_G=E_G-E_C-D_C(u;G_Q u-u),

the residual branch obeys

    E_R-E_C-D_C(u;R_Q u-u)>=-(p+1)E_C,

and therefore

    E_post-E_C-D_C(u;P_Q u-u)
       >=c_* A_G-(1-c_*)(p+1)E_C.                    (FTO5)

Alternatively, retaining all visibly positive terms in FTO1 and FTO4
gives a useful exact lower certificate

    E_post-E_C-D_C(u;P_Q u-u)
       >=c_* E_G+(1-c_*)E_R+p W_C(Q)-(p+1)E_C.       (FTO6)

The Gaussian outgoing overlap and the tested receiving-height term
W_C may both be retained. Neither one is automatically a structural
communication lower bound: their heights and their incoming physical
carrier are the actual ones.

## 3. Why the old incoming heat does not disappear by this split

In the existing full-clock rectangle a distinguished Q also contributes
the auxiliary incoming covariance bQ LL^T. Denote

    C'=C+bQ LL^T,     Heat_old(Q)=E_C'-E_C>=0.

The relevant finite action is then E_post-E_C', not E_post-E_C.
Consequently FTO5 gives exactly

    E_post-E_C'-D_C(u;P_Q u-u)
       >=c_* A_G-(1-c_*)(p+1)E_C-Heat_old(Q).         (FTO7)

The physical supporting derivative is still D_C. Replacing it by D_C'
would change the original signed Palm cancellation. Thus finite-rate
control of the residual branch is valid, but alone does not pay the
old frozen incoming heat. The full Bregman frame identity SP3 in
`challenge_base_frame_receiving_spatial_purification.md`, blob
**5e6f7b056acabb79857de0c6b72867fdec6d4d52**, reaches the same conclusion
by a different exact decomposition.

## 4. Truncate only the auxiliary future clock

Fix L in (0,infinity), independently of the physical path. Let N be the
unchanged original exogenous Poisson clock, with

    nu_a(dQ)=c_a Q^(-1-a)dQ,   0<a=sigma/2<1.

Define an AUXILIARY clock from its small marks only,

    dS^L_t=int_(0,L] Q N(dt,dQ),
    Sigma^L_(t,r)=int_(0,r](-u I,I)^T(-u I,I)dS^L_(t+u). (FTO8)

Use K_(b Sigma^L) for the current-target observation. This does not
delete a physical mark, a physical receiver, a source term, or an exit.
In particular the original physical trajectory still uses every Q>L
with its original row.

For a current mark Q<=L use the actual SDR height bridge and mirror copy
as before, but with strictly future Sigma^L. For Q>L there is no
auxiliary observer insertion to consume; use the finite physical jump
FTO2, FTO5, or FTO6 directly. At every sender the sum of the signed means
over these two disjoint regions is exactly

    int_(0,L] (P_Q u-u)nu_a(dQ)
      +int_(L,infinity)(P_Q u-u)nu_a(dQ)=L_original u. (FTO9)

Thus the FULL original PDE signed-height cancellation is preserved.
At finite classical bounded-height localization all terms are ordinary
integrable expressions after the original even small-mark pairing.
Passages to native unbounded heights must retain the nonnegative
receiving reserves or use the established cap order; FTO9 is not a
permission to form an infinity-minus-infinity expression.

Using only FTO2 on Q>L increases the physical relative overlap loss by

    c_large=(p+1)nu_a((L,infinity))
            =(p+1)(c_a/a)L^(-a).                     (FTO10)

There is NO large-mark incoming-heat debit because those marks were
never placed in the observer. A Gaussian subchannel can improve this
by retaining FTO6 on any finite band above L. The large-mark physical
loss is proportional to the present E, not to an absolute prior mass.

## 5. Intrinsic floor, monotonicity and the modified mirror carrier

The truncated auxiliary clock still has infinitely many small atoms
on every nonempty interval. Its Laplace exponent is

    psi_L(lambda)=c_a int_0^L(1-exp(-lambda Q))Q^(-1-a)dQ.

For lambda>=2/L, integration over [1/lambda,2/lambda] gives
psi_L(lambda)>=c lambda^a. Every negative moment of S^L(J) is therefore
finite by the elementary Mellin formula. More quantitatively,

    0<=psi_full(lambda)-psi_L(lambda)<=nu_a((L,infinity)),
    E[S^L(J)^(-m)]
      <=exp[|J|nu_a((L,infinity))] E[S(J)^(-m)].        (FTO11)

The finite fixed-grid two-interval argument of
`duality_intrinsic_clock_floor_and_actual_graph.md` consequently gives
the same almost-sure positive-lag Gramian floor and all inverse moments
on a fixed epsilon<=r<=R and fixed physical-time window, with genuine
L-dependent constants. No artificial Gaussian covariance floor is
needed.

Inverse shearing leaves Sigma^L_(t,r), an increasing positive matrix in
r. Thus current-target risk remains nondecreasing with age and its BV
variation remains bounded by its mass. The future endpoint cancellation
along the rectangle characteristic remains exact: only small auxiliary
clock atoms enter that derivative, and only Q<=L are filled with a
mirror copy. Large physical jumps are already accounted for by FTO2.

The complete-current positive scalar Palm carrier becomes

    int_(0,L]nu_a(dQ)int_0^Q f(Q-eta)deta
       =int_0^L w_L(q) f(q)dq,
    w_L(q)=(c_a/a)(q^(-a)-L^(-a))1_(0,L)(q).          (FTO12)

In particular w_L<= (c_a/a)q^(-a), but it has compact support.
The remaining future Gramian is formed from S^L, not from an independent
full stable clock silently substituted after this change. If a
nonnegative function of that future Gramian already has a full-clock
bound, conditioning the full clock on having no Q>L atom in the future
interval gives the safe comparison

    E f(Sigma^L_(t,r))
       <=exp[r nu_a((L,infinity))] E f(Sigma_(t,r)).    (FTO13)

This follows from the independent Poisson splitting and is valid for
any nonnegative measurable f, without a monotonicity assumption.
It supplies fixed-window integrability, not an automatic strict gain.

## 6. What this changes in the signed rectangle

At the same bounded classical, capped-height, positive-lag stage as
the existing finite-cap rectangle, the proof can use FTO9 for the
signed physical cancellation, retain the old local source/Fisher terms
only for Q<=L, and replace c0 by c0+c_large. All operational history
terms then use the actual small-mark clock and FTO12. Large physical
Gaussian and receiving-height gains from FTO6 may be retained as
additional nonnegative physical jump terms. Full true exits and all
physical exterior values remain exactly those of the original law.

This is a finite-stage derivation, not a claim that native scalar
passage or the strict final comparison is already completed for the
modified observer. Those steps must use the modified history, source,
and coarse quantities consistently.

## 7. The honest scale comparison still needed

The previous full-phase coarse construction uses two future marks of
size comparable to 1/(bR^2). A fixed L removes that particular event
when R is decreased below its admissible scale. Positivity of the
truncated Gramian does not replace its quantitative coarse probability.

Taking L comparable to 1/(bR^2), fixed during subsequent native limits,
retains an appropriate two-mark coarse band. Its extra physical loss
satisfies

    R c_large <= C_(p,a) b^a R^(1+2a).                (FTO14)

This can be made small. However the mixed current/future history at
ages r comparable to R can still use current q<L and a broad future
mark, so FTO14 alone does not remove the critical history mechanism.
Taking a much smaller L suppresses that mechanism but also changes the
coarse Gaussian common-component constant or its event probability.

A promising genuinely different comparison would keep the actual
large-Q Gaussian outgoing gain and/or W_C in FTO6 as a communication
or receiving-height term, while using the truncated observer only for
small-mark hypoelliptic regularisation. That gain has not yet been
bounded below on the full native law. The next executable question is
whether its actual receiver and transport geometry supplies a strict
coarse component without restoring the deleted incoming-heat cost.
