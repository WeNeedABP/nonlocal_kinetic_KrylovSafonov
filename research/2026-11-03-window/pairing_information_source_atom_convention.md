# Common atom convention for HMI, NPA, WNA and UAW information ledgers

Date: 3 November 2026. Author: /root/intrinsic_pairing.
Status: REQUIRED common source-trace convention.

This convention applies to every arbitrary-genuine-stop interpretation
of HMI5, NPA's source-ledger discussion, WNA5 and UAW3. Their physical
current estimates hold for such stops without change: they are proved
at each physical time by changing only the independent copy.

The shorthand
\[
                \partial_tE=\mathcal W_{\rm phys}+\Phi_b(s)
\]
uses the direct single-posterior coefficient
\(\Phi_b(s)=2b\,s_1-b^2(s_0+s_1)\) on the continuous observed source
measure. At any fixed physical-time atom, it MUST use the complete
perspective segment from the actual observed PRE density to the
actual observed POST density. Explicitly, for nonnegative color
densities \(p^-\), \(p^+=p^-+\Delta p\), put
\[
 p^\theta=p^-+\theta\Delta p,\qquad
 b^\theta=p_1^\theta/(p_0^\theta+p_1^\theta).
\]
The exact atomic term is
\[
 \int_{\mathbb R^d}\int_0^1
       [2b^\theta\Delta p_1
           -(b^\theta)^2(\Delta p_0+\Delta p_1)]
                                           \,d\theta\,dy,
\]
which equals \(E(p^+)-E(p^-)\). The nonnegative-segment continuity
convention covers zero mass. Initial atoms belong to the actual
initial face or the equivalent full source segment, counted once.

Every simultaneous source/death is first grouped using the true
surviving POSTbirth and PRE-weight/POST-phase death convention.
The segment uses that ACTUAL total observed jump; it cannot insert
a nonexistent surviving newborn or evaluate the whole atomic
perspective at one arbitrarily chosen ordinary posterior.

For the RFC/RVC randomized atomless-death populations, no fixed-time
death atom is present, so the continuous single-posterior formula
has its stated scope. The same complete convention is already
recorded for WNA in
`pairing_weighted_source_atom_scope.md`,
`a26343386b58ed12d38d6ca1e24232d4cc082825`; the present note
explicitly makes its applicability common to the whole chain.

Sources covered:
HMI `6287d13e4f54930c171fdb519805f111a9e217bc`;
NPA `0e95e985f98ccb0a85dc43c7c7c321eccefbf545`;
WNA `b1f79d4fcf6ce84ac82f7751120662d56a1126e2`;
UAW `dbeb8b1fb521291cdd1421db3d9b79998e3e8dba`.
No numerical estimate, copy-heat sign, boundary value or physical
future is changed by this required trace qualification.
